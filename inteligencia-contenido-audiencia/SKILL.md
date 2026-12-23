---
name: inteligencia-contenido-audiencia
description: Investiga referencias y creadores de contenido, identifica formatos con rendimiento excepcional, analiza métricas comparables de TikTok, Reels y Shorts, diseña experimentos editoriales y registra aprendizajes verificables. Úsala para ideas de alto impacto, hashtags, ganchos, retención, crecimiento y revisión de publicaciones; no para publicar ni generar video por sí sola.
---

# Inteligencia de contenido y audiencia

Convierte evidencia en decisiones editoriales repetibles. Es independiente de la producción audiovisual: entrega un brief que cualquier editor o agente puede ejecutar, y aprende de los resultados reales de cada publicación.

## 1. Determina qué decisión hay que tomar
- Distingue investigar referentes, preparar una pieza (gancho, enfoque, descripción, hashtags), diagnosticar rendimiento o medir una hipótesis. Define plataforma, audiencia y objetivo editorial; no presupongas viralidad como objetivo.
- Usa el acceso ya autorizado de solo lectura y herramientas disponibles: analytics propios, búsqueda web/plataforma, vidIQ si está conectado y dentro de la cuota autorizada, análisis local de referencias cuando sea permitido. Verifica fuente, fecha, unidad, coste y límites antes de consultar. No es requisito contratar una API ni superar un bloqueo. Si no hay acceso, registra faltantes; no inventes cifras o reproducciones.
- Para un enlace enviado como inspiración, estudia el video y, cuando sea posible, varios videos exitosos y típicos del mismo creador; distingue la observación directa de inferencias. Registra lo que sí pudiste ver/oír y qué no.

## 2. Referentes y oportunidades
Lee [investigacion.md](references/investigacion.md) para muestrear, medir rendimiento relativo al creador y analizar el lenguaje audiovisual. Contrasta referencias de varios creadores, preferentemente comparables por plataforma, tema, duración y edad de publicación. Separa alcance, interacción y retención: cada métrica responde preguntas diferentes.
- Extrae patrones transferibles del gancho, promesa, progresión, densidad de planos, cámara, color, movimiento, sonido, narración y cierre. No copies texto, voz identificable, audio, marcas ni secuencias protegidas. Transforma mecánicas en ideas originales.
- Al recomendar hashtags, extrae los que aparecen literalmente en posts verificados y relevantes; distingue frecuencia observada de efecto causal. Si no se puede comprobar el tag, deja claro que es sugerencia. Caption breve, original y acorde al objetivo; entrega hashtags separados si se solicitan.

## 3. Experimentos y diagnóstico
Lee [medicion.md](references/medicion.md) cuando existan métricas o se diseñe una prueba. Compara con la historia del canal a la misma edad de publicación y formatos similares. Conserva datos crudos, fecha, denominador y procedencia. No equipares métricas entre plataformas ni confundir ausente con cero.
- Selecciona una variable principal y una métrica de decisión antes de publicar. Observa 24h, 72h y 7d cuando el canal y autorización lo permitan, no fuerces frecuencia ni intervalos. No declares victoria o fracaso por una muestra pequeña.
- Para datos en CSV, ejecuta `python scripts/analizar_metricas.py datos.csv --hours 24 --tolerance 3` desde la carpeta de la skill (o con ruta absoluta al script). El cálculo local evita errores de denominadores, snapshots duplicados y comparaciones a edades distintas. Lee esquema y limitaciones en medicion.md.
- Distingue diagnóstico comprobado, hipótesis y próxima prueba; no atribuyas alcance a un hashtag o algoritmo sin evidencia. No recomiendes borrar automáticamente una publicación ni relanzar una versión sin autorización.

## 4. Entrega y aprendizaje
Usa [registro.md](references/registro.md) para una ficha breve con URLs, evidencias, brief original, hipótesis, datos posteriores y decisión. Mantén el historial de observaciones y modifica reglas solo cuando datos o pruebas las respalden; conserva también resultados negativos.
- Entrega una recomendación clara y el siguiente experimento más económico; incluye una nota de confianza y qué evidencia falta. No prometas vistas, ingresos o retención.
- Si existe la skill estudio-video-bajo-costo, pasa el brief a ella cuando el usuario solicite creación. En otros entornos usa el editor disponible. Respeta el presupuesto, aprobación de originales y autorización de publicación del usuario; esta skill no autoriza gastos, publicación, cambios de cuenta ni acciones de engagement.
