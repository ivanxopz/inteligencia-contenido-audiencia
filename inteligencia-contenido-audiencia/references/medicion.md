# Medición y diseño experimental

## Qué medir
| Métrica | Cálculo | Interpretación |
|---|---|---|
| Retención promedio | segundos promedio vistos / duración | Fracción media de duración; puede superar 100% por repeticiones. No es tasa de finalización. |
| Finalización | tasa reportada por plataforma | Quién llega al final según definición nativa. No inferir de promedio. |
| Interacción por vistas | likes, comentarios, guardados o compartidos / vistas × 100, cada uno por separado | Contribución según objetivo. Puede contar múltiples acciones por persona. |
| Interacción total por vistas | suma de cuatro acciones / vistas × 100, solo si los cuatro están disponibles | No significa porcentaje de personas. |
| Seguidores por 1000 vistas | seguidores atribuidos / vistas × 1000 | Conversión, si atribución disponible. |
| Velocidad | diferencia de vistas / horas entre dos observaciones | No dividir acumulado por edad y llamarlo velocidad reciente. |
| Factor relativo | vistas / mediana de vistas de otros posts comparables | Mismo creador, plataforma, formato, edad y duración; preferir n≥5. |

Para alcance único u otros denominadores, etiqueta claramente la base; usa definición nativa. Si hay variación por atribución, no mezcles orgánico y promocionado. No uses vistas para inferir usuarios únicos. Si se desconoce la fuente o el dato no está disponible, no inventar ni imputar cero. Los contadores cambian y pueden corregirse; una disminución requiere investigar antes de interpretar.

## Experimento antes de publicar
- Hipótesis concreta: p.ej. «una pregunta seguida de mini relato aumentará retención vs. definición directa». Define un resultado principal y secundarios (p. ej. retención y guardados); registra el criterio de decisión y presupuesto.
- Comparar pares de publicaciones equivalentes en formato, intención, duración y distribución aproximada. Cambia una variable relevante (gancho, duración, ritmo, música, cierre, descripción, etiquetas) cuando sea viable. Una actualización de varias variables es exploratoria, no causal. No recomendar publicar copias idénticas o spam.
- Tomar snapshots comparables, p. ej. 24h, 72h y 7d; evita comparar 2 horas de un clip con 7 días de otro. Un post nuevo puede recibir distribución en oleadas; 300 vistas no es umbral universal. Registra fechas y hora local/offset. Para n pequeños, señala incertidumbre; esperar más datos cuando sea razonable.
- Decide mantener, ajustar, repetir prueba o pausar formato. No extrapolar un solo resultado negativo a una temática entera; si el usuario ya descartó el formato, respetar decisión y conservar enseñanza. No eliminar ni publicar automáticamente.

## CSV para el script local
Codificación UTF-8 (BOM aceptado). Campos obligatorios: `platform,account,post_id,format,published_at,observed_at,duration_s,views`. Fecha ISO 8601 con zona (p.ej. 2026-01-01T10:00:00-03:00). Duración en segundos positivos. Contadores enteros exactos no negativos, sin separadores; views puede faltar. Opcionales: `likes,comments,shares,saves,avg_watch_s,completion_rate,reach,followers_gained`. completion_rate es fracción 0–1, no porcentaje. Campos vacíos significan desconocido. Notas, URLs, procedencia y flags de aproximación/pauta pueden guardarse aparte; no mezclar esas series. Pasar solo las filas de universo comparable; si no consta, no interpretar causalidad. 
El script elige la medición más cercana a --hours dentro de --tolerance (desempate: la última observación). Cohortes por plataforma, cuenta, formato y duración: ≤30, >30–60, >60–120, >120s. Factores usan mediana de otras publicaciones con vistas conocidas y mínimo configurable (por defecto 5); no calcula si mediana cero. No compara cuentas distintas ni plataformas. La selección temporal es una aproximación: consulta fechas y evita mezclar época antigua con actual o contenido pautado. El script no navega, no modifica cuentas, no almacena datos ni predice rendimiento. Imprime JSON a stdout. Los informes deben incluir limitaciones.
