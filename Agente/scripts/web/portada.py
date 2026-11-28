"""Genera la portada (index.md) de la web de apuntes a partir de Agente/config.json."""
import json
import sys
from pathlib import Path

vault = Path(sys.argv[1])
cfg = json.loads((vault / "Agente/config.json").read_text(encoding="utf-8"))
estudio = cfg["perfiles"]["estudio"]
salida = estudio["salida"]

filas = []
for slug, v in estudio["materias"].items():
    nombre = (v.get("nombre", slug) if isinstance(v, dict) else slug).replace("/", "-")  # "/" rompe el alias en Quartz
    prefijo = (v.get("prefijo") or nombre) if isinstance(v, dict) else nombre
    prefijo = prefijo.replace("/", "-")
    carpeta = vault / salida / slug
    temas = len(list((carpeta / "Apuntes").glob("*.md"))) if (carpeta / "Apuntes").exists() else 0
    mapa = f"{salida}/{slug}/{prefijo} - Mapa de estudio"
    if (vault / (mapa + ".md")).exists():
        filas.append((nombre, mapa, temas))

texto = ["---", "title: Apuntes", "---", "",
         "Web privada de solo lectura con los apuntes de la bóveda «Dos cerebros». "
         "Se ve solo dentro de la red Tailscale.", "",
         "- [[Humano/00 - Inicio|Inicio de la bóveda]]",
         f"- [[{salida}/00 - Indice de materias|Índice de materias]]", "",
         "## Materias", "", "| Materia | Temas |", "|---|---:|"]
texto += [f"| [[{mapa}\\|{nombre}]] | {temas} |" for nombre, mapa, temas in sorted(filas)]
texto += ["", "Cada tema tiene apunte, observaciones, práctica y soluciones. "
          "Los productos de IA están pendientes de revisión humana."]
print("\n".join(texto))
