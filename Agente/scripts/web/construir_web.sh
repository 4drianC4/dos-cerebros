#!/usr/bin/env bash
# Construye la web privada de apuntes con Quartz a partir de la carpeta Humano.
# Quartz vive fuera de la bóveda (QUARTZ_DIR) para no llenarla de dependencias.
set -euo pipefail
VAULT="$(cd "$(dirname "$0")/../../.." && pwd)"
WEB="$VAULT/Agente/scripts/web"
Q="${QUARTZ_DIR:-$HOME/.local/share/docsmd-web/quartz}"

if [ ! -d "$Q/node_modules" ]; then
  echo "Falta Quartz en $Q. Instalar con:"
  echo "  git clone --depth 1 --branch v4 https://github.com/jackyzha0/quartz.git \"$Q\" && (cd \"$Q\" && npm ci)"
  exit 1
fi

cp "$WEB/quartz.config.ts" "$Q/quartz.config.ts"
cp "$WEB/quartz.layout.ts" "$Q/quartz.layout.ts"
cp "$WEB/custom.scss" "$Q/quartz/styles/custom.scss"
mkdir -p "$Q/content"
# Solo el cerebro Humano: originales, estudio, comentarios y demostración. Nada de Agente ni Trabajo.
rm -rf "$Q/content/Humano"
cp -a "$VAULT/Humano" "$Q/content/Humano"
rm -rf "$Q/content/Humano/.obsidian" "$Q/content/Humano/.trash"
python3 "$WEB/sanear.py" "$Q/content/Humano"
python3 "$WEB/portada.py" "$VAULT" > "$Q/content/index.md"
cd "$Q" && npx quartz build
echo "Web lista en $Q/public"
