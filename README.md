# Controle Estudos

Controle Estudos é um aplicativo para acompanhar sessões de estudo, metas e livros, com duas versões: desktop (PyQt6) e Android (Kivy).

## Principais recursos
- Registro rápido de sessões (tópico + minutos)
- Painel com totais diários/semanais e sequência
- Gestão de metas, tópicos e livros
- Painéis básicos de análises no desktop
- Dados salvos localmente em SQLite

## Capturas de tela
Adicione suas imagens em `docs/screenshots/` e atualize os links abaixo.

![Dashboard](docs/screenshots/dashboard.png)
![Livros](docs/screenshots/livros.png)

## Tecnologias
- Desktop: PyQt6
- Android: Kivy + Buildozer
- Banco local: SQLite

## Estrutura do projeto
- `study_control/`: código do app desktop
- `android_app/`: código do app Android (Kivy)
- `packaging/`: scripts de empacotamento (PyInstaller/AppImage/DEB)
- `buildozer.spec`: configuração de compilação Android

## Início rápido (desktop)
```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python -m study_control.main
```

## Compilação Android (Buildozer)
Pré-requisitos:
- Python 3.11 recomendado (Buildozer funciona melhor com 3.11)
- JDK 17
- Android SDK/NDK (via Buildozer)

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install kivy buildozer
buildozer -v android debug
```

## APK de release
```bash
buildozer -v android release
```

## Empacotamento (desktop)
Veja `packaging/README.md`.

## Armazenamento de dados
- Desktop: `~/.local/share/controle_estudos/<user>/study_control.db`
- Android: `user_data_dir` do app (ver `android_app/storage.py`)
