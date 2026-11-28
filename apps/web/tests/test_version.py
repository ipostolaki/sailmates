import json
import tempfile
from pathlib import Path

from django.test import TestCase, override_settings

from apps.web.version import get_app_version


class AppVersionTest(TestCase):
    @override_settings(BASE_DIR=Path("/nonexistent"))
    def test_get_app_version_missing_file(self):
        self.assertIsNone(get_app_version())

    def test_get_app_version_invalid_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            version_path = Path(tmp) / "static" / "sailmates" / "version.json"
            version_path.parent.mkdir(parents=True)
            version_path.write_text("not-json", encoding="utf-8")
            with override_settings(BASE_DIR=Path(tmp)):
                self.assertIsNone(get_app_version())

    def test_get_app_version_empty_version(self):
        with tempfile.TemporaryDirectory() as tmp:
            version_path = Path(tmp) / "static" / "sailmates" / "version.json"
            version_path.parent.mkdir(parents=True)
            version_path.write_text(json.dumps({"version": ""}), encoding="utf-8")
            with override_settings(BASE_DIR=Path(tmp)):
                self.assertIsNone(get_app_version())
