import json
from pathlib import Path

from django.conf import settings


def get_app_version() -> str | None:
    """SemVer pin from static/sailmates/version.json (None if missing or invalid)."""
    path = Path(settings.BASE_DIR) / "static" / "sailmates" / "version.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except OSError, json.JSONDecodeError:
        return None
    version = data.get("version")
    if not isinstance(version, str) or not version.strip():
        return None
    return version.strip()
