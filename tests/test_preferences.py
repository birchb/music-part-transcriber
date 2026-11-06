from pathlib import Path
import importlib.util
import json
import tempfile
import unittest

MODULE = Path(__file__).resolve().parents[1] / "skills/music-part-transcriber/scripts/preferences.py"
spec = importlib.util.spec_from_file_location("preferences", MODULE)
prefs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prefs)


class Preferences(unittest.TestCase):
    def test_unset_read_does_not_create_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "missing" / "preferences.json"
            self.assertEqual(prefs.load(path), {})
            self.assertFalse(path.exists())

    def test_choices_persist_and_preserve_other_keys(self):
        with tempfile.TemporaryDirectory(prefix="preference spaces ") as tmp:
            path = Path(tmp) / "preferences.json"
            path.write_text(json.dumps({"other": "retained"}))
            for policy in prefs.POLICIES:
                prefs.save(path, policy)
                self.assertEqual(prefs.load(path), {"other": "retained", "musescore_policy": policy})

    def test_invalid_settings_preserved(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "preferences.json"
            for text in ('{bad', '[]', '{"musescore_policy":"never"}'):
                path.write_text(text)
                with self.assertRaises(ValueError):
                    prefs.save(path, "ask")
                self.assertEqual(path.read_text(), text)
