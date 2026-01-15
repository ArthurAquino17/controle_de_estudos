from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any, Dict, List

CONFIG_DIR = Path(os.path.expanduser("~/.config/controle_estudos"))
CONFIG_PATH = CONFIG_DIR / "config.json"
DEFAULT_CONFIG = {
    "active_user": "default",
    "users": ["default"],
    "language": "pt",
    "update_url": "",
    "drive_client_secrets": "",
    "drive_folder_id": "",
}


def _ensure_config_dir() -> None:
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)


def load_config() -> Dict[str, Any]:
    _ensure_config_dir()
    if not CONFIG_PATH.exists():
        save_config(DEFAULT_CONFIG.copy())
        return DEFAULT_CONFIG.copy()
    with CONFIG_PATH.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    merged = DEFAULT_CONFIG.copy()
    merged.update(data)
    if not merged.get("users"):
        merged["users"] = ["default"]
    if not merged.get("active_user"):
        merged["active_user"] = merged["users"][0]
    return merged


def save_config(config: Dict[str, Any]) -> None:
    _ensure_config_dir()
    with CONFIG_PATH.open("w", encoding="utf-8") as handle:
        json.dump(config, handle, indent=2, sort_keys=True)


def _normalize_user(name: str) -> str:
    cleaned = "".join(ch for ch in name.strip() if ch.isalnum() or ch in ("-", "_"))
    return cleaned or "default"


def list_users() -> List[str]:
    return load_config()["users"]


def add_user(name: str) -> str:
    config = load_config()
    normalized = _normalize_user(name)
    if normalized not in config["users"]:
        config["users"].append(normalized)
    config["active_user"] = normalized
    save_config(config)
    return normalized


def set_active_user(name: str) -> str:
    config = load_config()
    normalized = _normalize_user(name)
    if normalized not in config["users"]:
        config["users"].append(normalized)
    config["active_user"] = normalized
    save_config(config)
    return normalized


def get_active_user() -> str:
    return load_config()["active_user"]


def get_language() -> str:
    return load_config()["language"]


def set_language(language: str) -> None:
    config = load_config()
    config["language"] = language
    save_config(config)


def get_update_url() -> str:
    return load_config()["update_url"]


def set_update_url(url: str) -> None:
    config = load_config()
    config["update_url"] = url
    save_config(config)


def get_drive_client_secrets() -> str:
    return load_config()["drive_client_secrets"]


def set_drive_client_secrets(path: str) -> None:
    config = load_config()
    config["drive_client_secrets"] = path
    save_config(config)


def get_drive_folder_id() -> str:
    return load_config()["drive_folder_id"]


def set_drive_folder_id(folder_id: str) -> None:
    config = load_config()
    config["drive_folder_id"] = folder_id
    save_config(config)
