# Inteligencia de contenido y audiencia

Agent Skill independiente para estudiar referentes audiovisuales, detectar oportunidades editoriales, diseñar experimentos y medir resultados. Complementa un editor o estudio local, no genera ni publica videos automáticamente.

## Instalación
Copia la carpeta `inteligencia-contenido-audiencia` completa a la ruta de skills compatible con tu agente (en Codex, habitualmente `~/.codex/skills/` o la ubicación de proyecto reconocida por tu versión). Requiere un agente con capacidad de leer fuentes; Python 3.10+ solo para el análisis CSV opcional. No requiere GPU, biblioteca externa, API de pago ni cuenta nueva. El acceso a métricas depende de fuentes autorizadas y disponibilidad.

Ejemplo: «Usa $inteligencia-contenido-audiencia. Analiza este reel y otros del creador; identifica patrones de edición y ganchos y propone una adaptación original. No uses créditos.».

Para métricas: `python inteligencia-contenido-audiencia/scripts/analizar_metricas.py datos.csv --hours 24 --tolerance 3`. Consulta el esquema en references/medicion.md.

Edición privada de revisión v0.1.0. No se incluyen datos de cuentas reales, credenciales, material de referencia ni licencias de terceros. Sin licencia de distribución adoptada por ahora.
