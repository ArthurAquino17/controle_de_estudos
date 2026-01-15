Packaging guide

Requirements:
- python3-venv
- pyinstaller
- appimagetool (for AppImage)

Build with PyInstaller:
1) .venv/bin/pip install pyinstaller
2) .venv/bin/pyinstaller packaging/study_control.spec

Build AppImage (basic):
1) Build with PyInstaller
2) Run packaging/build_appimage.sh

Build DEB (basic):
1) Build with PyInstaller
2) Run packaging/build_deb.sh
