# Dos cerebros

**Un método de estudio con Obsidian, IA y retroalimentación humana.**

El sistema separa el trabajo en dos "cerebros":

| Cerebro | Carpeta | Qué contiene |
|---|---|---|
| Humano | `Humano/Materias` | Tus apuntes y materiales originales, uno por materia. El sistema no los modifica. |
| Humano | `Humano/Estudio` | Lo que genera la IA, por materia y por tema: apunte mejorado, observaciones, práctica y soluciones. Además, un simulacro por materia. |
| Humano | `Humano/Comentarios` | Tus pedidos de corrección sobre las notas generadas. |
| Humano | `Humano/Demostracion` | Guion, avance científico, guía de scripts, resultados y pósteres. |
| Agente | `Agente/` | Configuración, criterios de calidad, controlador, plantillas, pruebas, estado e historial de ejecuciones. |

Tú aportas los materiales, el agente los procesa, tú practicas y comentas lo que esté mal, y el agente corrige. Ninguna corrección se da por buena hasta que la aceptas.

---

## Manual de uso

### 1. Requisitos

- **Linux o macOS** con `bash`.
- **Python 3.10 o superior**. El controlador no usa dependencias externas de Python.
- **Un motor de IA:** Claude Code CLI (`claude`), Codex CLI (`codex`) u **opencode con sus modelos gratuitos** (`opencode`, ver sección 3b). Con `auto` se usa el primero instalado, en ese orden: Codex, Claude, opencode. No hace falta ninguna clave API: se usa la sesión del CLI.
- **Obsidian** para leer y comentar las notas.
- **Opcional:**
  - `pdftotext` (paquete `poppler-utils`) para extraer el texto de los PDF.
  - El plugin **Templater** de Obsidian para comentar sin consola.
  - Node.js para la web y el póster.
  - Tailscale para leer los apuntes desde el celular.

### 2. Instalación

```bash
git clone https://github.com/4drianC4/dos-cerebros.git
```

```bash
cd dos-cerebros && chmod +x estudiar.sh
```

```bash
./estudiar.sh ayuda
```

Abre la carpeta `dos-cerebros` en Obsidian como bóveda (*Abrir carpeta como bóveda*). La nota de entrada es `Humano/00 - Inicio.md`.

Para comentar desde Obsidian, instala el plugin comunitario **Templater** y, en sus ajustes, pon `Agente/plantillas` en *Template folder location*.

Todos los comandos de este manual se ejecutan desde la raíz del repo.

### 3. Uso diario en cinco pasos

1. **Agregar una materia.** Copia tus apuntes (Markdown, PDF, texto) a `Humano/Materias/<Materia>` y regístrala:

   ```bash
   ./estudiar.sh registrar-todo
   ```

   O, con un id y un nombre propios:

   ```bash
   ./estudiar.sh nueva "Humano/Materias/Sistemas Operativos" sistemas-operativos "Sistemas Operativos"
   ```

2. **Generar el material de estudio:**

   ```bash
   ./estudiar.sh generar sistemas-operativos
   ```

   Por cada tema se crean cuatro notas en `Humano/Estudio/<id>/`: apunte mejorado, observaciones, práctica y soluciones. Al final se crea un simulacro con sus soluciones. Los archivos empiezan por el nombre de la materia, por ejemplo `Robótica - 04 Morfología - Práctica.md`.

3. **Estudiar.** Lee el apunte (➕ marca lo que añadió la IA), haz la práctica y el simulacro, y solo después mira las soluciones.

4. **Comentar lo que esté mal.** Puedes hacerlo desde Obsidian o desde la consola (sección 5).

5. **Revisar antes de entregar o exponer:**

   ```bash
   ./estudiar.sh revisar
   ```

### 3b. Usar modelos gratuitos de opencode

Con [opencode](https://opencode.ai) puedes generar y corregir sin pagar suscripción, usando los modelos gratuitos de OpenCode Zen (los que terminan en `-free`).

1. Instala opencode:

   ```bash
   curl -fsSL https://opencode.ai/install | bash
   ```

2. Comprueba qué modelos gratuitos tienes:

   ```bash
   opencode models | grep -- -free
   ```

3. Usa `opencode` como motor en cualquier comando que lo acepte:

   ```bash
   ./estudiar.sh generar robotica opencode
   ```

   ```bash
   ./estudiar.sh comentarios opencode
   ```

**Cómo funciona.** El controlador prueba los modelos gratuitos uno por uno. Si un modelo llegó a su límite de uso, no está disponible o no devuelve un JSON válido, pasa al siguiente. En `Agente/ejecuciones/<ID>/tarea.json` queda anotado qué modelo respondió (`"modelo"`). El modelo corre sin herramientas, en una carpeta vacía, y solo recibe el paquete de la materia.

**Elegir los modelos.** Por defecto se usan todos los `-free`, empezando por `deepseek-v4.1-flash-free`. Para fijar tu propia lista, en orden de preferencia:

```bash
export DOS_CEREBROS_OPENCODE_MODELOS="opencode/deepseek-v4.1-flash-free,opencode/mimo-v2.6-flash-free"
```

También puedes poner esa lista en `Agente/config.json`, bajo la clave `"opencode_modelos"`. Si un modelo tarda demasiado, se corta a los 30 minutos; puedes cambiar ese tiempo con `DOS_CEREBROS_OPENCODE_TIMEOUT` (en segundos).

**Límites de los modelos gratuitos:**

- Tienen un **límite de uso compartido**: cuando se agota, fallan todos a la vez hasta que se libera. Si ves `Free usage limit reached`, espera un rato o usa otro motor.
- Su ventana de contexto suele ser menor. Si una materia completa no cabe, genera por unidades con `--fuente` (sección 6).
- No garantizan el formato de salida tan bien como Claude o Codex. Si un modelo devuelve algo inválido, no se publica nada y se prueba el siguiente.
- Lo que envías pasa por los servidores de OpenCode y del proveedor del modelo. No uses estos modelos con material que no quieras compartir.

### 4. Comandos de `estudiar.sh`

| Comando | Qué hace |
|---|---|
| `estado` | Tabla de materias con fuentes, temas completos y estado del simulacro. |
| `nueva <carpeta> [id] [nombre]` | Registra una materia en `Agente/config.json`, la mueve a `Humano/Materias` y la inventaría. |
| `detectar` | Lista las carpetas de materias que todavía no están registradas. |
| `registrar-todo` | Registra todas las carpetas detectadas. |
| `actualizar [materia]` | Tras añadir o editar apuntes originales: reinventaría y regenera los mapas y el índice. |
| `generar <materia\|todas> [motor]` | Genera los temas completos y el simulacro. `motor` puede ser `auto` (por defecto), `claude`, `codex` u `opencode`. Con `todas` se saltan las materias ya completas. |
| `preparar <materia>` | Arma el paquete para la IA sin llamarla. Queda en `Agente/ejecuciones/<ID>/prompt.txt`. |
| `publicar <tarea> <carpeta>` | Publica productos escritos a mano o por otro agente (ver sección 6). |
| `comentar <nota> "<texto>"` | Crea un comentario de corrección sobre una nota. |
| `corregir <C-ID> <materia>` | Pide a la IA que atienda ese comentario. |
| `aceptar <C-ID>` | Acepta una corrección que ya revisaste. |
| `comentarios [motor]` | Hace una pasada: convierte los borradores y corrige los comentarios pendientes. |
| `vigilar [motor]` | Igual que `comentarios`, pero en bucle (lo usa el servicio automático). |
| `verificar` | Comprueba que los originales no cambiaron, comparando sus hashes SHA-256. |
| `revisar` | Corre las pruebas, busca enlaces rotos y genera el informe técnico. |
| `web` | Reconstruye la web privada de apuntes (Quartz). |

### 5. Comentar y corregir

#### Desde Obsidian (sin consola)

1. Abre en modo edición la nota de `Humano/Estudio` que quieres corregir.
2. Pulsa `Ctrl+P` y elige **Templater: Insert Comentar esta nota**. Si eliges la opción «Create…», se crea una nota vacía.
3. Escribe qué hay que corregir y confirma. Se crea un borrador en `Humano/Comentarios`; la nota abierta no se toca.
4. Si el servicio automático está activo, en menos de un minuto el borrador se convierte en un comentario `C-…` y la IA corrige la nota. Sin el servicio, ejecuta:

   ```bash
   ./estudiar.sh comentarios
   ```

5. Revisa la nota corregida. Si te convence, cambia la propiedad `estado` del comentario a `aceptado_por_humano`.

También sirve crear a mano una nota en `Humano/Comentarios` cuya primera línea sea un enlace a la nota a corregir (por ejemplo `[[Algoritmos - 06 Divide y vencerás]]`) y, debajo, el pedido.

**Si algo falla:**

- El comentario queda con `estado: error` y una propiedad `error` que explica el motivo.
- Para reintentar, vuelve a poner `estado: pendiente`.
- El registro está en `Agente/estado/comentarios.log`.

#### Desde la consola

```bash
./estudiar.sh comentar "Humano/Estudio/algoritmos/Algoritmos - 06 Divide y vencerás.md" "Explica mejor la fase de combinación y añade un ejercicio."
```

```bash
./estudiar.sh corregir C-xxxxxxxxxx algoritmos
```

Revisa la nota y, si está bien:

```bash
./estudiar.sh aceptar C-xxxxxxxxxx
```

Cada corrección guarda la versión anterior en `Agente/ejecuciones/<ID>/anteriores/`.

#### Servicio automático (opcional, Linux con systemd)

En `Agente/servicios/` hay dos plantillas de servicio. Para instalar el de comentarios, que revisa `Humano/Comentarios` cada 20 segundos:

```bash
mkdir -p ~/.config/systemd/user && sed "s|__VAULT__|$PWD|g" Agente/servicios/dos-cerebros-comentarios.service > ~/.config/systemd/user/dos-cerebros-comentarios.service
```

```bash
systemctl --user daemon-reload && systemctl --user enable --now dos-cerebros-comentarios
```

```bash
systemctl --user status dos-cerebros-comentarios
```

### 6. Uso avanzado del controlador

`estudiar.sh` es un atajo de `Agente/scripts/dos_cerebros.py`, que también se puede usar directamente:

```bash
python3 Agente/scripts/dos_cerebros.py --vault . inventariar
```

```bash
python3 Agente/scripts/dos_cerebros.py --vault . generar --materia algoritmos --fuente "Humano/Materias/Algoritmos/Teoria/9.2 Divide para vencer.md"
```

```bash
python3 Agente/scripts/dos_cerebros.py --vault . ejecutar <ID>
```

```bash
python3 Agente/scripts/dos_cerebros.py --vault . pruebas
```

- `--fuente` procesa una sola unidad. Úsalo cuando una materia completa no cabe en el contexto del modelo.
- `ejecutar <ID>` lanza una tarea que antes solo se preparó con `preparar`.
- `pruebas` corre las pruebas locales, que no llaman a la IA.
- `python3 Agente/scripts/dos_cerebros.py --help` muestra todos los subcomandos.

**Publicar productos redactados fuera del controlador** (por ejemplo, por un agente interactivo). Primero ejecuta `./estudiar.sh preparar <materia>` y luego `./estudiar.sh publicar <ID> <carpeta>`. La carpeta debe tener esta forma:

```
<carpeta>/
├── apuntes/        un .md por tema; primera línea: # NN Tema
├── observaciones/  mismo título que el apunte
├── practicas/      mismo título que el apunte
├── soluciones/     mismo título, más una con título "# Simulacro"
├── simulacro.md    primera línea: # Simulacro
└── resumen.txt     opcional
```

El controlador rechaza la entrega si algún tema no tiene sus cuatro piezas. También añade la línea en blanco que Obsidian necesita antes de cada tabla.

### 7. Web privada para leer desde el celular (opcional)

`./estudiar.sh web` convierte la carpeta `Humano` en una web de solo lectura con [Quartz](https://quartz.jzhao.xyz/), con buscador, grafo y modo oscuro. La web no incluye `Agente/`.

1. Instala Quartz fuera del repo (solo una vez):

   ```bash
   git clone --depth 1 --branch v4 https://github.com/jackyzha0/quartz.git ~/.local/share/docsmd-web/quartz && (cd ~/.local/share/docsmd-web/quartz && npm ci)
   ```

2. Constrúyela cada vez que cambien los apuntes:

   ```bash
   ./estudiar.sh web
   ```

3. Para servirla en `127.0.0.1:8484`, instala `Agente/servicios/dos-cerebros-web.service` igual que el servicio de comentarios.
4. Para abrirla solo a tus dispositivos, usa Tailscale:

   ```bash
   tailscale serve --bg --http=80 8484
   ```

   No uses `tailscale funnel`, porque la publicaría en internet.

### 8. Regenerar el póster (opcional)

```bash
mkdir -p ~/.cache/poster && cd ~/.cache/poster && npm install pptxgenjs@3.12.0
```

```bash
NODE_PATH=~/.cache/poster/node_modules node Agente/scripts/poster/generar_poster.js
```

Regenerar sobrescribe `Humano/Demostracion/Poster cientifico.pptx`. Si lo editaste a mano, guarda una copia antes.

---

## Buenas prácticas y límites

- No lances dos generaciones a la vez sobre la misma materia.
- Para cambios puntuales, usa comentarios en vez de regenerar la materia entera.
- Si cambias originales, ejecuta `verificar` antes de `actualizar`. Así ves qué cambió antes de fijar la nueva referencia.
- `Agente/ejecuciones/` guarda el texto completo de tus materiales: no lo compartas sin revisarlo.
- El material generado es **IA pendiente de revisión**. El controlador comprueba destinos, referencias, duplicados y cambios concurrentes, pero no puede comprobar que cada afirmación sea correcta.
- Los simulacros son propuestas del sistema, no predicciones de exámenes.

## Más documentación

- `Agente/README.md`: arquitectura del controlador.
- `Agente/criterios.md`: contrato de calidad que recibe la IA en cada paquete.
- `Humano/Demostracion/03 - Guia de scripts.md`: guía detallada.
- `Humano/Demostracion/04 - Resultados tecnicos.md`: resultados y pruebas.
