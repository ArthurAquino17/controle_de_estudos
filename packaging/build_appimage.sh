#!/usr/bin/env bash
set -euo pipefail

APPDIR=dist/AppDir
BIN=dist/controle_estudos/controle_estudos

rm -rf "$APPDIR"
mkdir -p "$APPDIR/usr/bin"
cp "$BIN" "$APPDIR/usr/bin/"

cat > "$APPDIR/controle_estudos.desktop" <<'EOF'
[Desktop Entry]
Type=Application
Name=Controle Estudos
Exec=controle_estudos
Icon=controle_estudos
Categories=Education;
EOF

if command -v appimagetool >/dev/null 2>&1; then
  appimagetool "$APPDIR" dist/ControleEstudos.AppImage
else
  echo "appimagetool not found"
  exit 1
fi
