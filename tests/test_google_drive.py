"""Regression checks for the configurable Google Drive header link."""
import subprocess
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
assert.equal(window.DASHBOARD_CONFIG.googleDriveUrl, 'https://drive.google.com/');
const link = {hidden: true, removeAttribute(name) { delete this[name]; }};
let config = {googleDriveUrl: window.DASHBOARD_CONFIG.googleDriveUrl};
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


if __name__ == '__main__':
    unittest.main()
