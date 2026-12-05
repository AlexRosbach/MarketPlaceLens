from __future__ import annotations

import unittest
from pathlib import Path

from app.main import static_page_response


class StaticPageTests(unittest.TestCase):
    def test_index_assets_are_versioned(self) -> None:
        response = static_page_response("index.html")
        html = response.body.decode("utf-8")

        self.assertNotIn("__ASSET_VERSION__", html)
        self.assertIn("/static/app.js?v=", html)
        self.assertIn("/static/styles.css?v=", html)
        self.assertEqual(response.headers["cache-control"], "no-store")

    def test_setup_includes_scraping_notice_before_form(self) -> None:
        response = static_page_response("setup.html")
        html = response.body.decode("utf-8")

        notice_index = html.index("Hinweis zu Scraping und Plattformregeln")
        form_index = html.index('id="setup-form"')
        self.assertLess(notice_index, form_index)
        self.assertIn("Kleinanzeigen", html)
        self.assertIn("Nutzungsbedingungen", html)

    def test_index_includes_facebook_setup_guide(self) -> None:
        response = static_page_response("index.html")
        html = response.body.decode("utf-8")

        self.assertIn('data-i18n="settings.facebookGuideTitle"', html)
        self.assertIn("https://www.facebook.com/marketplace/", html)

    def test_app_uses_browser_language_when_unset(self) -> None:
        app_js = (Path(__file__).resolve().parents[1] / "app" / "static" / "app.js").read_text(encoding="utf-8")

        self.assertIn("detectBrowserLanguage", app_js)
        self.assertIn("navigator.languages", app_js)
        self.assertIn('savedLanguage || detectBrowserLanguage()', app_js)

    def test_quick_job_has_kleinanzeigen_notebook_category(self) -> None:
        app_js = (Path(__file__).resolve().parents[1] / "app" / "static" / "app.js").read_text(encoding="utf-8")

        self.assertIn('"Elektronik > Notebooks"', app_js)
        self.assertIn('"notebooks"', app_js)
        self.assertIn('"278"', app_js)

    def test_marktplaats_is_selectable_and_builds_search_urls(self) -> None:
        app_js = (Path(__file__).resolve().parents[1] / "app" / "static" / "app.js").read_text(encoding="utf-8")
        index_html = (Path(__file__).resolve().parents[1] / "app" / "static" / "index.html").read_text(encoding="utf-8")

        self.assertIn('marktplaats: [', app_js)
        self.assertIn('slug: "fietsen-en-brommers"', app_js)
        self.assertIn('https://www.marktplaats.nl', app_js)
        self.assertIn('value="marktplaats"', index_html)


if __name__ == "__main__":
    unittest.main()
