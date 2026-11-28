"""Ajusta la COPIA del contenido para Quartz (nunca los originales de la bóveda).

Algunas notas empiezan con `---` como separador; Quartz lo toma por frontmatter YAML y aborta.
Si el bloque inicial no es YAML válido de tipo diccionario, ese primer `---` se cambia por `***`
(también es una línea horizontal en Markdown).
"""
import re
import sys
from pathlib import Path

import yaml

content = Path(sys.argv[1])
ajustadas = 0
for f in content.rglob("*.md"):
    text = f.read_text(encoding="utf-8", errors="replace")
    body = text.lstrip()
    if not body.startswith("---"):
        continue
    m = re.match(r"\A---\r?\n(.*?)\r?\n---\s*(\r?\n|\Z)", body, re.S)
    ok = False
    if m:
        try:
            ok = isinstance(yaml.safe_load(m.group(1)) or {}, dict)
        except yaml.YAMLError:
            ok = False
    if not ok:
        f.write_text("***" + body[3:], encoding="utf-8")
        ajustadas += 1

# Quartz muestra el nombre del archivo como título y la nota repite su `# Título`:
# en la copia, el primer H1 pasa a ser el título de la página y se quita del cuerpo.
titulos = 0
for f in content.rglob("*.md"):
    text = f.read_text(encoding="utf-8", errors="replace")
    m = re.match(r"\A---\r?\n(.*?)\r?\n---[ \t]*\r?\n", text, re.S)
    meta, body = ({}, text) if not m else (yaml.safe_load(m.group(1)) or {}, text[m.end():])
    h = re.match(r"\A\s*#[ \t]+(.+?)[ \t]*\r?\n", body)
    if not h or not isinstance(meta, dict) or "title" in meta:
        continue
    meta["title"] = h.group(1).strip()
    front = yaml.safe_dump(meta, allow_unicode=True, sort_keys=False)
    f.write_text("---\n" + front + "---\n" + body[h.end():], encoding="utf-8")
    titulos += 1
print(f"Copias ajustadas para Quartz: {ajustadas}; títulos tomados del encabezado: {titulos}")
