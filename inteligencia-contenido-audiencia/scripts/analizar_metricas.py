#!/usr/bin/env python3
"""Cálculos de publicaciones comparables; solo depende de la biblioteca estándar."""
import argparse
import csv
import json
import math
import statistics
from datetime import datetime
from pathlib import Path

REQUIRED = {"platform", "account", "post_id", "format", "published_at",
            "observed_at", "duration_s", "views"}
COUNTERS = ("views", "likes", "comments", "shares", "saves", "reach", "followers_gained")

def number(raw, field, integer=False, required=False):
    if raw is None or not raw.strip():
        if required:
            raise ValueError(f"{field}: dato obligatorio vacío")
        return None
    value = int(raw) if integer else float(raw)
    if not math.isfinite(value) or value < 0:
        raise ValueError(f"{field}: debe ser un número finito no negativo")
    return value

def stamp(raw, field):
    value = datetime.fromisoformat(raw.replace("Z", "+00:00"))
    if value.tzinfo is None or value.utcoffset() is None:
        raise ValueError(f"{field}: requiere fecha ISO 8601 con zona horaria")
    return value

def bucket(seconds):
    return "0-30" if seconds <= 30 else "31-60" if seconds <= 60 else "61-120" if seconds <= 120 else "120+"

def load(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source)
        missing = REQUIRED - set(reader.fieldnames or ())
        if missing:
            raise ValueError("Faltan columnas: " + ", ".join(sorted(missing)))
        rows = []
        identities = {}
        for line, raw in enumerate(reader, 2):
            try:
                row = {k: (raw[k] or "").strip() for k in ("platform", "account", "post_id", "format")}
                if not all(row.values()):
                    raise ValueError("identidad incompleta")
                row["platform"] = row["platform"].casefold()
                published = stamp(raw["published_at"], "published_at")
                observed = stamp(raw["observed_at"], "observed_at")
                age = (observed - published).total_seconds() / 3600
                duration = number(raw["duration_s"], "duration_s", required=True)
                if age < 0 or duration <= 0:
                    raise ValueError("observación anterior a publicación o duración no positiva")
                key = tuple(row[k] for k in ("platform", "account", "post_id"))
                identity = (published, row["format"], duration)
                if key in identities and identities[key] != identity:
                    raise ValueError("snapshots del mismo post con fecha, formato o duración contradictorios")
                identities[key] = identity
                row.update(published_at=published, observed_at=observed, age_h=age, duration_s=duration)
                for field in COUNTERS:
                    row[field] = number(raw.get(field), field, integer=True)
                row["avg_watch_s"] = number(raw.get("avg_watch_s"), "avg_watch_s")
                row["completion_rate"] = number(raw.get("completion_rate"), "completion_rate")
                if row["completion_rate"] is not None and row["completion_rate"] > 1:
                    raise ValueError("completion_rate es fracción de 0 a 1")
                rows.append(row)
            except (ValueError, TypeError, AttributeError) as error:
                raise ValueError(f"Fila {line}: {error}") from error
    return rows

def ratio(numerator, denominator, scale=100):
    return None if numerator is None or not denominator else round(numerator / denominator * scale, 4)

def analyze(rows, hours=24, tolerance=3, min_baseline=5):
    selected = {}
    for row in rows:
        distance = abs(row["age_h"] - hours)
        if distance > tolerance:
            continue
        key = tuple(row[k] for k in ("platform", "account", "post_id"))
        old = selected.get(key)
        if old is None or (distance, -row["observed_at"].timestamp()) < (abs(old["age_h"] - hours), -old["observed_at"].timestamp()):
            selected[key] = row
    result = []
    for key, row in sorted(selected.items()):
        peers = [other["views"] for other_key, other in selected.items()
                 if other_key != key and other_key[:2] == key[:2]
                 and other["format"] == row["format"]
                 and bucket(other["duration_s"]) == bucket(row["duration_s"])
                 and other["views"] is not None]
        baseline = statistics.median(peers) if len(peers) >= min_baseline else None
        counts = [row[k] for k in ("likes", "comments", "shares", "saves")]
        out = dict(row)
        out["published_at"] = row["published_at"].isoformat()
        out["observed_at"] = row["observed_at"].isoformat()
        out["age_h"] = round(row["age_h"], 3)
        out["duration_bucket_s"] = bucket(row["duration_s"])
        for field in ("likes", "comments", "shares", "saves"):
            out[field + "_per_100_views"] = ratio(row[field], row["views"])
        out["interactions_per_100_views"] = ratio(sum(counts), row["views"]) if all(x is not None for x in counts) else None
        out["followers_per_1000_views"] = ratio(row["followers_gained"], row["views"], 1000)
        out["mean_watch_pct"] = ratio(row["avg_watch_s"], row["duration_s"])
        out["completion_pct"] = None if row["completion_rate"] is None else round(row["completion_rate"] * 100, 4)
        out["baseline_n"] = len(peers)
        out["baseline_median_views"] = baseline
        out["views_factor"] = ratio(row["views"], baseline, 1)
        result.append(out)
    return {"target_age_h": hours, "tolerance_h": tolerance, "minimum_baseline_n": min_baseline,
            "input_snapshots": len(rows), "selected_posts": len(result), "posts": result,
            "limitations": ["Muestra aproximada a edad objetivo; revisar época, pauta y comparabilidad.",
                            "Ausente o denominador cero se devuelve como null. No implica causalidad."]}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv")
    parser.add_argument("--hours", type=float, default=24)
    parser.add_argument("--tolerance", type=float, default=3)
    parser.add_argument("--min-baseline", type=int, default=5)
    args = parser.parse_args()
    if not math.isfinite(args.hours) or not math.isfinite(args.tolerance) or args.hours < 0 or args.tolerance < 0 or args.min_baseline < 1:
        parser.error("edad y tolerancia finitas no negativas; mínimo de cohorte >= 1")
    try:
        print(json.dumps(analyze(load(args.csv), args.hours, args.tolerance, args.min_baseline),
                         ensure_ascii=True, indent=2, allow_nan=False))
    except (ValueError, OSError) as error:
        parser.error(str(error))

if __name__ == "__main__":
    main()
