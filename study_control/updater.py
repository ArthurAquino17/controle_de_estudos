from __future__ import annotations

import urllib.request


def _parse_version(version: str) -> tuple:
    parts = []
    for item in version.strip().split("."):
        try:
            parts.append(int(item))
        except ValueError:
            parts.append(item)
    return tuple(parts)


def check_update(current_version: str, url: str) -> tuple[bool, str]:
    with urllib.request.urlopen(url, timeout=5) as response:
        remote = response.read().decode("utf-8").strip()
    has_update = _parse_version(remote) > _parse_version(current_version)
    return has_update, remote
