from __future__ import annotations

from pathlib import Path
from typing import Optional

from pydrive2.auth import GoogleAuth
from pydrive2.drive import GoogleDrive

from .settings import CONFIG_DIR


def _settings_path() -> Path:
    return CONFIG_DIR / "drive_settings.yaml"


def _credentials_path() -> Path:
    return CONFIG_DIR / "drive_credentials.json"


def _write_settings(client_secrets_path: str) -> None:
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    settings_content = f"""
client_config_backend: file
client_config_file: {client_secrets_path}
save_credentials: True
save_credentials_backend: file
save_credentials_file: {_credentials_path()}
get_refresh_token: True
""".lstrip()
    _settings_path().write_text(settings_content, encoding="utf-8")


def _get_drive(client_secrets_path: str) -> GoogleDrive:
    _write_settings(client_secrets_path)
    gauth = GoogleAuth(settings_file=str(_settings_path()))
    gauth.LocalWebserverAuth()
    return GoogleDrive(gauth)


def sync_export(json_path: str, folder_id: Optional[str], client_secrets_path: str) -> str:
    if not client_secrets_path:
        raise ValueError("Missing client secrets path")
    drive = _get_drive(client_secrets_path)
    metadata = {"title": Path(json_path).name}
    if folder_id:
        metadata["parents"] = [{"id": folder_id}]
    upload = drive.CreateFile(metadata)
    upload.SetContentFile(json_path)
    upload.Upload()
    return upload["id"]
