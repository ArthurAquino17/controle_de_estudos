#!/usr/bin/env bash
set -euo pipefail

APPNAME=controle-estudos
VERSION=0.1.0
ARCH=amd64
ROOT=dist/deb

rm -rf "$ROOT"
mkdir -p "$ROOT/DEBIAN" "$ROOT/usr/bin"
cp dist/controle_estudos/controle_estudos "$ROOT/usr/bin/$APPNAME"

cat > "$ROOT/DEBIAN/control" <<EOF
Package: $APPNAME
Version: $VERSION
Section: education
Priority: optional
Architecture: $ARCH
Maintainer: User <user@example.com>
Description: Controle de estudos em Python
EOF

dpkg-deb --build "$ROOT" dist/${APPNAME}_${VERSION}_${ARCH}.deb
