Android build (Kivy + Buildozer)

Prerequisitos (Ubuntu):
- Python 3.11 recomendado (Buildozer ainda nao suporta bem Python 3.13)
- Java JDK 17
- buildozer (pip)
- SDK/NDK via buildozer

Passos:
1) python3 -m venv .venv
2) .venv/bin/pip install kivy buildozer
3) buildozer init (ja forneci buildozer.spec)
4) buildozer -v android debug

Instalar no device:
- buildozer android deploy run

Observacao:
- O banco SQLite do Android fica em user_data_dir do app.
