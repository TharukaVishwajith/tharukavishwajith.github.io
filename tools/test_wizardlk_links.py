"""Check the links from this site to the Wizard LK community after `bundle exec jekyll build`.

Run from the repository root: python3 tools/test_wizardlk_links.py
"""
import json
import re
import unittest
from pathlib import Path

from test_bilingual import ARTICLE_PATHS, Page

HOME = {"si": "https://wizardlk.com/", "en": "https://wizardlk.com/en"}
GUIDE = {"si": "https://wizardlk.com/learn-ai", "en": "https://wizardlk.com/en/learn-ai"}
YOUTUBE = "https://www.youtube.com/wizardlk"


class WizardLkLinks(unittest.TestCase):
    def test_short_address_opens_the_community_site(self):
        page = Page("/wizardlk/")
        self.assertTrue(page.attrs("link", rel="canonical", href=HOME["si"]))
        self.assertTrue(page.attrs("meta", **{"http-equiv": "refresh", "content": "0; url=" + HOME["si"]}))
        self.assertTrue(page.attrs("a", href=HOME["si"]))
        self.assertNotIn("/wizardlk/", Path("_site/sitemap.xml").read_text())

    def test_wizard_lab_links_to_the_community_in_the_language_of_the_page(self):
        for lang, prefix in [("si", "/learn/"), ("en", "/learn/en/")]:
            for path in [""] + [a + "/" for a in ARTICLE_PATHS]:
                with self.subTest(lang=lang, path=path):
                    page = Page(prefix + path)
                    for url in [HOME[lang], GUIDE[lang], YOUTUBE]:
                        self.assertTrue(page.attrs("a", href=url), url)
                    other = "en" if lang == "si" else "si"
                    self.assertFalse(page.attrs("a", href=HOME[other]))

    def test_links_give_credit(self):
        for path in Path("_site").rglob("*.html"):
            for tag in re.findall(r"<a [^>]*https://wizardlk\.com[^>]*>", path.read_text()):
                self.assertNotIn("nofollow", tag, path)

    def test_home_page_names_the_founder(self):
        page = Page("/")
        self.assertTrue(page.attrs("a", href=HOME["en"]))
        self.assertTrue(page.attrs("a", href=GUIDE["en"]))
        blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', page.source, re.S)
        data = {item.get("@id"): item for item in map(json.loads, blocks)}
        community = data["https://wizardlk.com/#organization"]
        self.assertEqual(community["founder"]["@id"], "https://tharuka.xyz/#person")
        self.assertIn(community["founder"]["@id"], data)
        self.assertIn(YOUTUBE, community["sameAs"])


if __name__ == "__main__":
    unittest.main()
