# Ejecutar el prototipo

Todos los comandos se ejecutan desde la raíz de la bóveda:

```bash
cd /home/adrian/Documents/docsmd
```

Se necesita Python 3.10 o superior y **Codex CLI o Claude Code CLI** instalado con sesión iniciada (`--motor auto` elige Codex si existe; si no, Claude). `pdftotext` es opcional para extraer PDF; ya está disponible en este equipo. El agente usa tu sesión de Codex; no se fijó un modelo ni se añadió una clave API. Las ejecuciones consumen los recursos de esa sesión.

## Inventariar y comprobar

```bash
python3 Agente/scripts/dos_cerebros.py inventariar
python3 Agente/scripts/dos_cerebros.py verificar
```

Inventariar actualiza la referencia de hashes al estado actual; no es un respaldo. Verificar compara contra ese inventario. Si cambias originales, primero verifica y revisa las diferencias antes de volver a inventariar. Las extracciones y los compendios se reconstruyen.

## Preparar sin llamar a la IA

```bash
python3 Agente/scripts/dos_cerebros.py preparar --materia algoritmos --curso
```

Prepara un paquete con todo el texto extraíble de la materia, sin truncarlo. No analiza capturas ni la geometría de dibujos. El ID aparece en la terminal y la solicitud queda en Agente/ejecuciones/ID/prompt.txt. Un paquete grande puede superar el contexto o los límites del modelo; en ese caso usa `--fuente` para procesar una unidad, no recortes silenciosamente.

## Generar

```bash
python3 Agente/scripts/dos_cerebros.py generar --materia algoritmos --curso
python3 Agente/scripts/dos_cerebros.py generar --materia automatas --curso
python3 Agente/scripts/dos_cerebros.py generar --materia estructura --curso
```

Ejecuta una materia por vez. Se generan **temas completos**: por cada tema, un apunte mejorado, sus observaciones, su práctica y sus soluciones (mismo título `NN Tema`), y al final un simulacro de la materia con sus soluciones. Todos los archivos empiezan por la materia: `Robótica - 04 Morfología….md`, `Robótica - 04 Morfología… - Práctica.md`, `Robótica - Simulacro.md`. El controlador rechaza una entrega en la que algún tema quede sin observaciones, práctica o soluciones. Si repites un curso se reemplazan esas notas después de comprobar que no cambiaron durante la ejecución; la versión anterior se conserva en la ejecución. Para cambios puntuales usa comentarios en vez de regenerar todo.

Para una unidad específica:

```bash
python3 Agente/scripts/dos_cerebros.py generar --materia algoritmos --fuente 'Humano/Materias/Algoritmos/Teoria/9.2 Divide para vencer.md'
```

Para ejecutar una tarea que solo habías preparado (sustituye ID por el identificador real):

```bash
python3 Agente/scripts/dos_cerebros.py ejecutar ID
```

## Comentar desde Obsidian, sin consola

El servicio `docsmd-comentarios` revisa Humano/Comentarios cada 20 segundos y aplica solo los comentarios nuevos.

1. Abre la nota de Humano/Estudio que quieras corregir, en modo edición.
2. Abre la paleta de comandos (`Ctrl+P`), escribe «Comentar esta nota» y elige **Templater: Insert Comentar esta nota** (no la opción «Create…», que crea una nota vacía). Si quieres, asígnale un atajo en Ajustes → Atajos de teclado.
3. Escribe qué hay que corregir y confirma. La plantilla no escribe nada en la nota abierta: crea un borrador en Humano/Comentarios.
4. En menos de un minuto el borrador se convierte en un comentario `C-…` y la IA corrige esa nota. La corrección suele tardar entre 20 segundos y unos minutos.
5. Revisa la nota corregida. Si te convence, cambia la propiedad `estado` del comentario a `aceptado_por_humano`.

También sirve crear a mano cualquier nota en Humano/Comentarios cuya primera línea sea un enlace a la nota (`[[Algoritmos - 06 Divide y vencerás]]`) y luego el pedido. El servicio espera 15 segundos sin cambios antes de leerla, para no tomarla a medio escribir.

**Si algo falla:**

- El comentario queda con `estado: error` y una propiedad `error` que dice el motivo.
- Para reintentar, vuelve a poner `estado` en `pendiente`.
- Si el borrador no indica una nota válida, recibe la propiedad `error` y se reintenta en cuanto lo editas.
- El registro de todo lo que hace el servicio está en `Agente/estado/comentarios.log`.

```bash
systemctl --user status docsmd-comentarios
```

```bash
systemctl --user stop docsmd-comentarios
```

Sin el servicio, `./estudiar.sh comentarios` hace una sola pasada.

## Dejar un comentario desde la consola

```bash
python3 Agente/scripts/dos_cerebros.py comentar 'Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio.md' 'Explica con más detalle la fase de combinación de MergeSort y añade un ejercicio. Conserva el resto del apunte.'
```

El script crea una nota en Humano/Comentarios y muestra un ID `C-…`. Puedes editar el cuerpo de esa nota en Obsidian. Conserva las propiedades superiores; `objetivo` indica la nota que se corregirá.

## Pedir la corrección y revisarla

Sustituye `C-ID` por el ID mostrado:

```bash
python3 Agente/scripts/dos_cerebros.py corregir C-ID --materia algoritmos
python3 Agente/scripts/dos_cerebros.py verificar
```

Para preparar una corrección sin ejecutarla, agrega `--solo-preparar`.

El comentario pasa de pendiente a atendido pendiente de revisión. Solo después de revisar la nueva nota:

```bash
python3 Agente/scripts/dos_cerebros.py aceptar C-ID
```

Aceptar confirma la atención de ese comentario; no certifica todo el contenido del apunte. No se detectan comentarios de plugins, anotaciones de PDF ni mensajes escritos en otras partes de la bóveda; solo las notas de Humano/Comentarios.

## Historial y errores

Cada ejecución conserva tarea, prompt, respuesta, registro, publicación y notas anteriores. Si falla Codex o la validación, se informa en terminal. Una respuesta fallida no se publica como resultado válido. El controlador comprueba destinos, referencias declaradas, duplicados y cambios concurrentes; no evalúa automáticamente la verdad de cada afirmación ni la fidelidad de cada enlace dentro del texto.

No ejecutes dos generaciones simultáneas sobre la misma materia. No publiques los paquetes de ejecución sin revisarlos: contienen texto completo de tus materiales.

Documentación de la integración: [Codex, modo no interactivo](https://learn.chatgpt.com/docs/non-interactive-mode).

## Atajos diarios: `estudiar.sh`

Desde la raíz de la bóveda (`./estudiar.sh ayuda` muestra todo):

```bash
./estudiar.sh estado
```

```bash
./estudiar.sh nueva "Material/Carrera/Sistemas Operativos" sistemas-operativos "Sistemas Operativos"
```

```bash
./estudiar.sh actualizar robotica
```

```bash
./estudiar.sh generar robotica claude
```

```bash
./estudiar.sh generar todas
```

```bash
./estudiar.sh revisar
```

| Comando | Qué hace |
|---|---|
| `estado` | Tabla de materias, fuentes, notas de IA, temas completos y simulacro |
| `nueva <carpeta> [id] [nombre]` | Registra la materia en `Agente/config.json`, la mueve a `Humano/Materias` con `git mv`, actualiza enlaces con ruta completa e inventaría |
| `detectar` / `registrar-todo` | Encuentra carpetas de materias sin registrar en `Humano/Materias` o `Material/Carrera` y, si se pide, las registra |
| `actualizar [materia]` | Tras añadir o editar apuntes originales: reinventaría y regenera mapas e índice |
| `generar <materia\|todas> [motor]` | Genera los temas completos y el simulacro; `todas` omite materias ya completas |
| `preparar` + `publicar <tarea> <carpeta>` | Prepara el paquete y publica productos escritos como Markdown: carpetas `apuntes/`, `observaciones/`, `practicas/` y `soluciones/` con un `.md` por tema (primera línea `# NN Tema`, la misma en las cuatro; opcional `<!-- fuentes: ruta1; ruta2 -->`), `simulacro.md` (`# Simulacro`), sus soluciones en `soluciones/` con título `# Simulacro`, y opcional `resumen.txt`. Las tablas reciben automáticamente la línea en blanco que Obsidian necesita. Avisa si alguna fuente con texto no la cita ningún apunte |
| `comentar`, `corregir`, `aceptar` | Ciclo de retroalimentación descrito arriba |
| `comentarios`, `vigilar` | Aplican los comentarios nuevos sin intervención (el servicio usa `vigilar`) |
| `revisar` | Pruebas locales, búsqueda de enlaces rotos e informe técnico |

### Flujo para una materia nueva

1. Copia tus apuntes a `Material/Carrera/<Materia>` o directamente a `Humano/Materias/<Materia>`.
2. `./estudiar.sh registrar-todo` (o `nueva`).
3. `./estudiar.sh generar <id>`.
4. Revisa el apunte y las soluciones; comenta lo que esté mal.
5. `./estudiar.sh revisar` antes de exponer.

Cada paso deja traza en `Agente/ejecuciones/<ID>`: `tarea.json` registra el motor usado (`codex`, `claude` o `agente-interactivo`).

## Comprobar el prototipo y actualizar el informe

```bash
python3 Agente/scripts/dos_cerebros.py pruebas
python3 Agente/scripts/dos_cerebros.py informe
```

Las pruebas locales no llaman a la IA. El informe reúne integridad frente a la referencia inicial, productos publicados y estado de pruebas; no calcula mejora educativa.

## Regenerar el póster

El póster editable está en `Humano/Demostracion/Poster cientifico.pptx`; puede modificarse directamente en PowerPoint o LibreOffice Impress. Para regenerarlo con las cifras actuales (materias, archivos, productos, pruebas) se necesita Node.js y la biblioteca `pptxgenjs`:

```bash
mkdir -p ~/.cache/poster && cd ~/.cache/poster && npm install pptxgenjs@3.12.0
```

```bash
NODE_PATH=~/.cache/poster/node_modules node Agente/scripts/poster/generar_poster.js
```

Regenerar sobrescribe los cambios hechos a mano en el `.pptx`; guarda una copia antes si lo editaste.

## Leer los apuntes desde el celular (web privada con Tailscale)

`./estudiar.sh web` convierte la carpeta `Humano` en una web de solo lectura con [Quartz](https://quartz.jzhao.xyz/): buscador, grafo, enlaces entre notas y modo oscuro. Hay que ejecutarlo después de publicar o corregir apuntes para que la web se actualice.

- Quartz está instalado fuera de la bóveda, en `~/.local/share/docsmd-web/quartz` (para no llenarla de dependencias). La configuración y los scripts están en `Agente/scripts/web/`.
- La web no incluye `Agente` ni `Trabajo`. Solo se ajusta la **copia** que usa Quartz (títulos y separadores iniciales); los originales no se tocan.
- Un servicio de usuario (`docsmd-web.service`) la sirve en `127.0.0.1:8484`; nadie puede entrar directamente desde la red.
- `tailscale serve` la expone solo a los dispositivos de tu red Tailscale. **No** se usa `tailscale funnel`, que la abriría a internet.

Configuración inicial (una sola vez, requiere contraseña de administrador):

```bash
sudo tailscale set --operator=$USER
```

```bash
tailscale serve --bg --http=80 8484
```

En el celular: instalar la app de Tailscale, iniciar sesión con la misma cuenta y abrir `http://laptop-zenbook.taild117b0.ts.net/`. La laptop debe estar encendida. Para dejar de publicarla: `tailscale serve reset`.
