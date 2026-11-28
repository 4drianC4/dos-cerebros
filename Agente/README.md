# Cerebro Agente

Contiene configuración, criterios, controlador, extracciones e historial. No requiere que el estudiante lo edite para cada sesión.

- `config.json`: perfiles y materias autorizadas (13 materias con `ruta` en `Humano/Materias` y `nombre`). Trabajo está desactivado.
- `criterios.md`: contrato de calidad y límites del procesamiento.
- `scripts/dos_cerebros.py`: inventario, generación (motor Codex o Claude Code), registro y traslado de materias, publicación desde Markdown, comentarios, correcciones, índice y revisión de enlaces.
- `../estudiar.sh`: atajos de uso diario para el estudiante.
- `estado/reubicaciones.json`: registro del traslado de Material/Carrera a Humano/Materias.
- `estado/`: manifiestos, texto extraído y referencia inicial de hashes.
- `ejecuciones/`: encargos y resultados trazables; pueden contener todo el texto de los materiales.
- `tests/`: pruebas de integridad, aislamiento de perfiles y cambios concurrentes.

El controlador usa `codex exec` en modo lectura o `claude -p --tools "" --json-schema` (sin herramientas) y recibe JSON estructurado. Con `aplicar-carpeta` también puede publicar productos redactados por un agente interactivo, con la misma validación. Después valida y publica dentro del perfil de estudio. Los criterios se incluyen en cada paquete. No es un plugin de Obsidian ni un servicio en segundo plano.

Productos del perfil estudio: por cada tema `NN Tema`, un apunte mejorado, sus observaciones, su práctica y sus soluciones (mismo título, carpetas `Apuntes/`, `Observaciones/`, `Practicas/` y `Soluciones/`), y un simulacro por materia con sus soluciones. El controlador rechaza una entrega de curso con temas incompletos y añade la línea en blanco que Obsidian exige antes de cada tabla.

La separación de perfiles se controla al construir el contexto y al validar las referencias declaradas. El modo lectura no constituye un aislamiento de lectura completo del sistema operativo. La petición indica al modelo que no use herramientas y que se limite al paquete recibido. Para un futuro producto con clientes hará falta un aislamiento adicional por cliente y proceso.

No se ha cambiado la configuración de Obsidian. Los originales se trasladaron a Humano/Materias con `git mv`; solo un archivo de Estructura 2/2025 cambió una ruta de incrustación (ver `estado/reubicaciones.json`). No ejecutar publicación de clientes con este perfil académico.

Guía del estudiante: [[Humano/Demostracion/03 - Guia de scripts]].
