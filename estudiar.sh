#!/usr/bin/env bash
# Atajos para el método «Dos cerebros». Ejecutar desde cualquier lugar:
#   ./estudiar.sh ayuda
set -euo pipefail

VAULT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DC=(python3 "$VAULT/Agente/scripts/dos_cerebros.py" --vault "$VAULT")

uso() {
  cat <<'TXT'
Uso: ./estudiar.sh <comando> [argumentos]

  estado                         Materias, fuentes, temas completos y simulacro
  nueva <carpeta> [id] [nombre]  Registra una materia, la mueve a Humano/Materias e inventaría
  detectar                       Lista carpetas de materias sin registrar
  registrar-todo                 Registra todas las carpetas detectadas
  actualizar [materia]           Reinventaría originales (tras añadir apuntes) y regenera mapas
  generar <materia|todas> [motor]  Genera temas completos y simulacro (motor: auto|claude|codex|opencode)
  preparar <materia>             Prepara el paquete sin llamar a la IA
  publicar <tarea> <carpeta>     Publica productos en Markdown (apuntes/, observaciones/, practicas/, soluciones/, simulacro.md)
  comentar <nota> "<texto>"      Crea un comentario de corrección
  corregir <C-ID> <materia>      Pide a la IA la corrección del comentario
  aceptar <C-ID>                 Acepta una corrección ya revisada
  comentarios                    Una pasada: convierte borradores y corrige comentarios pendientes
  vigilar                        Igual, sin parar (lo usa el servicio docsmd-comentarios)
  verificar                      Comprueba que los originales no cambiaron
  revisar                        Pruebas + enlaces + informe técnico
  web                            Reconstruye la web privada de apuntes (Quartz) para leer desde el celular
  ayuda                          Muestra esta ayuda
TXT
}

cmd="${1:-ayuda}"; shift || true
case "$cmd" in
  estado)          "${DC[@]}" materias ;;
  nueva)
    [[ $# -ge 1 ]] || { echo "Falta la carpeta"; exit 1; }
    carpeta="$1"; nombre="${3:-$(basename "$carpeta")}"
    id="${2:-$(python3 -c 'import sys,unicodedata,re;t=unicodedata.normalize("NFKD",sys.argv[1]).encode("ascii","ignore").decode().lower();print(re.sub(r"[^a-z0-9]+","-",t).strip("-"))' "$nombre")}"
    "${DC[@]}" agregar-materia "$id" "$carpeta" --nombre "$nombre" ;;
  detectar)        "${DC[@]}" detectar ;;
  registrar-todo)  "${DC[@]}" detectar --registrar ;;
  actualizar)
    if [[ $# -ge 1 ]]; then "${DC[@]}" inventariar --materia "$1"; else "${DC[@]}" inventariar; fi
    "${DC[@]}" indice ;;
  generar)
    [[ $# -ge 1 ]] || { echo "Indica una materia o 'todas'"; exit 1; }
    motor="${2:-auto}"
    if [[ "$1" == "todas" ]]; then "${DC[@]}" generar-todo --motor "$motor"
    else "${DC[@]}" generar --materia "$1" --curso --motor "$motor"; fi ;;
  preparar)        "${DC[@]}" preparar --materia "$1" --curso ;;
  publicar)        "${DC[@]}" aplicar-carpeta "$1" "$2" ;;
  comentar)        "${DC[@]}" comentar "$1" "$2" ;;
  corregir)        "${DC[@]}" corregir "$1" --materia "$2" ;;
  aceptar)         "${DC[@]}" aceptar "$1" ;;
  comentarios)     "${DC[@]}" procesar-comentarios --motor "${1:-auto}" ;;
  vigilar)         "${DC[@]}" vigilar --motor "${1:-auto}" ;;
  verificar)       "${DC[@]}" verificar ;;
  revisar)
    "${DC[@]}" pruebas
    "${DC[@]}" enlaces
    "${DC[@]}" informe ;;
  web)
    "$VAULT/Agente/scripts/web/construir_web.sh"
    echo "Desde un dispositivo de tu red Tailscale: http://$(tailscale status --json 2>/dev/null | python3 -c 'import json,sys;print(json.load(sys.stdin)["Self"]["DNSName"].rstrip("."))' 2>/dev/null || echo '<equipo>.ts.net')/" ;;
  ayuda|-h|--help) uso ;;
  *) echo "Comando desconocido: $cmd"; uso; exit 1 ;;
esac
