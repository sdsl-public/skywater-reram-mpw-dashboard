"""Regression checks for the configurable Google Drive header link."""
import subprocess
import hashlib
import importlib.util
import json
import os
import shutil
import tempfile
from unittest.mock import patch
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class GoogleDriveTests(unittest.TestCase):
    def test_header_links_are_adjacent_and_share_style(self):
        html = (ROOT / 'site/index.html').read_text(encoding='utf-8')
        theme = (ROOT / 'site/theme.css').read_text(encoding='utf-8')
        css = (ROOT / 'site/styles.css').read_text(encoding='utf-8')
        self.assertIn('class="text-link github-link header-link" data-repo-link', html)
        self.assertIn('class="text-link header-link drive-link" id="google-drive-link"', html)
        self.assertLess(html.index('data-repo-link'), html.index('id="google-drive-link"'))
        self.assertIn('id="google-drive-link" target="_blank" rel="noopener noreferrer" hidden', html)
        self.assertIn('data-icon="google-drive"', html)
        self.assertIn(':is(.github-link,.header-link){border:', theme)
        self.assertIn('.header-links{display:flex;', css)
        self.assertIn('max-width:420px', css)

    def test_link_configuration_and_url_validation(self):
        app = (ROOT / 'site/app.js').read_text(encoding='utf-8')
        config = (ROOT / 'site/config.js').read_text(encoding='utf-8')
        start = app.index('  function renderGoogleDriveLink() {')
        end = app.index("  $$('[data-repo-link]')", start)
        script = "global.window={};\n" + config + "\n" + app[start:end] + r"""
const assert = require('node:assert/strict');
const link = {hidden: true, removeAttribute(name) { delete this[name]; }};
let config = {googleDriveUrl: 'https://drive.google.com/'};
const $ = selector => selector === '#google-drive-link' ? link : null;
renderGoogleDriveLink();
assert.equal(link.hidden, false);
assert.equal(link.href, 'https://drive.google.com/');
config.googleDriveUrl = 'https://drive.google.com/drive/folders/example';
renderGoogleDriveLink();
assert.equal(link.href, config.googleDriveUrl);
assert.equal(link.hidden, false);
for (const invalid of [null, undefined, '', '  ', 'javascript:alert(1)',
  'http://drive.google.com/', 'https://drive.google.com.evil.example/',
  'https://drive.google.com@evil.example/', 'https://user@drive.google.com/',
  'https://drive.google.com:444/', 'not a URL']) {
  config.googleDriveUrl = invalid;
  renderGoogleDriveLink();
  assert.equal(link.hidden, true);
  assert.equal(link.href, undefined);
}
"""
        result = subprocess.run(['node', '-e', script], capture_output=True,
                                text=True, timeout=10)
        self.assertEqual(result.returncode, 0, result.stderr)


class RepositoryVariableTests(unittest.TestCase):
    def load_builder(self):
        spec = importlib.util.spec_from_file_location("drive_build", ROOT / "scripts/build.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module

    def read_config(self, path):
        script = "global.window={};\n" + path.read_text(encoding="utf-8")
        script += "\nprocess.stdout.write(JSON.stringify(window.DASHBOARD_CONFIG));"
        result = subprocess.run(["node", "-e", script], capture_output=True, text=True, timeout=10)
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def assert_version(self, destination):
        digest = hashlib.sha256((destination / "config.js").read_bytes()).hexdigest()[:16]
        self.assertIn(f'src="./config.js?v={digest}"', (destination / "index.html").read_text(encoding="utf-8"))

    def test_repository_variable_precedence_fallback_and_cache(self):
        module = self.load_builder()
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            shutil.copytree(ROOT / "site", root / "site")
            module.ROOT = root
            source = root / "site/config.js"
            original = source.read_bytes()
            fallback = self.read_config(source)
            destination = root / "_site"
            with patch.dict(os.environ):
                os.environ.pop("GOOGLE_DRIVE_URL", None)
                module.main()
            self.assertEqual((destination / "config.js").read_bytes(), original)
            self.assert_version(destination)
            fallback_index = (destination / "index.html").read_bytes()

            new_url = "https://drive.google.com/drive/folders/example?usp=sharing&x=%22"
            for value, expected in [(new_url, new_url), ("OFF", None)]:
                with patch.dict(os.environ, {"GOOGLE_DRIVE_URL": value}):
                    module.main()
                effective = self.read_config(destination / "config.js")
                self.assertEqual(effective, {**fallback, "googleDriveUrl": expected})
                self.assert_version(destination)
                self.assertNotEqual((destination / "index.html").read_bytes(), fallback_index)
                self.assertEqual(source.read_bytes(), original)

            with patch.dict(os.environ, {"GOOGLE_DRIVE_URL": " "}):
                module.main()
            self.assertEqual((destination / "config.js").read_bytes(), original)
            self.assertEqual((destination / "index.html").read_bytes(), fallback_index)

    def test_rejects_invalid_repository_variable_without_writing(self):
        module = self.load_builder()
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "config.js"
            original = b"window.DASHBOARD_CONFIG = {};\n"
            path.write_bytes(original)
            for value in ["javascript:alert(1)", "http://drive.google.com/",
                          "https://drive.google.com.evil.example/",
                          "https://user@drive.google.com/",
                          "https://drive.google.com:444/", "https://drive.google.com/\na"]:
                with self.subTest(value=value):
                    with patch.dict(os.environ, {"GOOGLE_DRIVE_URL": value}):
                        with self.assertRaisesRegex(RuntimeError, "GOOGLE_DRIVE_URL"):
                            module.apply_google_drive_variable(path)
                    self.assertEqual(path.read_bytes(), original)

    def test_workflow_passes_only_public_variable_and_verifies_artifact(self):
        workflow = (ROOT / ".github/workflows/pages.yml").read_text(encoding="utf-8")
        self.assertIn("GOOGLE_DRIVE_URL: $" + "{{ vars.GOOGLE_DRIVE_URL }}", workflow)
        self.assertIn("sha256sum _site/config.js", workflow)
        self.assertIn("sha256sum _site/index.html", workflow)
        self.assertIn("os.environ['CONFIG_SHA256']", workflow)
        self.assertIn("os.environ['INDEX_SHA256']", workflow)


if __name__ == '__main__':
    unittest.main()
