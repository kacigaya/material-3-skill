"""Tests for tools/whats_new.py. Run: python3 -m unittest discover -s tests -v"""
import datetime
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import whats_new as w


class WhatsNewTest(unittest.TestCase):
    def test_maven_versions(self):
        xml = "".join(f"<version>{v}</version>" for v in ["1.4.0", "1.5.0-rc01", "1.5.0", "1.6.0-alpha02", "1.6.0-alpha10"])
        self.assertEqual(w.maven_versions(xml), ("1.5.0", "1.6.0-alpha10"))
        self.assertEqual(w.maven_versions("<version>1.0.0-alpha01</version>"), (None, "1.0.0-alpha01"))

    def test_release_entries_and_markdown(self):
        page = ('<h3 id="1.6.0-alpha02" data-text="x">Version 1.6.0-alpha02</h3><p>December 02, 2026</p>'
                '<h4>API Changes</h4><ul><li>Added <code>Shapes.full</code>.</li></ul>'
                '<h3 id="1.6.0-alpha01">Version 1.6.0-alpha01</h3><p>November 18, 2026</p>')
        entries = w.release_entries(page)
        self.assertEqual([(v, d) for v, d, _ in entries], [("1.6.0-alpha02", "December 02, 2026"), ("1.6.0-alpha01", "November 18, 2026")])
        md = w.to_markdown(entries[0][2])
        self.assertIn("#### API Changes", md)
        self.assertIn("- Added `Shapes.full`.", md)
        self.assertIn("#### Bug Fixes", w.to_markdown("<p><strong>Bug Fixes</strong></p><ul><li><p>a</p></li><li>b</li></ul>"))
        self.assertIn("- a\n- b", w.to_markdown("<ul><li><p>a</p></li><li>b</li></ul>"))

    def test_markdown_escapes_html_outside_code(self):
        md = w.to_markdown("<li>Use <code>List&lt;T&gt;</code> for List&lt;T&gt; &lt;img onerror=x&gt;</li>")
        self.assertIn("`List<T>`", md)
        self.assertIn("List&lt;T&gt; &lt;img onerror=x&gt;", md)
        self.assertNotIn("<img", md)

    def test_jekyll_page_disables_liquid(self):
        page = w.jekyll_page("a {{ site.title }} {% endraw %} b")
        self.assertTrue(page.startswith("{% raw %}\n") and page.endswith("{% endraw %}\n"))
        self.assertEqual(page.count("{% endraw"), 1)

    def test_sitemap_grouping_and_posts(self):
        xml = ("<url><loc>https://m3.material.io/components/buttons/specs</loc><lastmod>2026-12-08</lastmod></url>"
               "<url><loc>https://m3.material.io/components/buttons/overview</loc><lastmod>2026-12-01</lastmod></url>"
               "<url><loc>https://m3.material.io/styles/color/roles</loc><lastmod>2026-01-01</lastmod></url>"
               "<url><loc>https://m3.material.io/blog/x</loc><lastmod>2026-12-09</lastmod></url>"
               "<url><loc>https://m3.material.io/whats-new-at-io26</loc><lastmod>2026-12-09</lastmod></url>")
        groups = w.recent_pages(w.sitemap_entries(xml), datetime.date(2026, 12, 10), 30)
        self.assertEqual([g for g, _ in groups], ["components/buttons"])
        self.assertEqual(len(groups[0][1]), 2)
        self.assertTrue(w.is_post("https://m3.material.io/whats-new-at-io26"))
        self.assertFalse(w.is_post("https://m3.material.io/components/x"))
        self.assertEqual(w.post_url("https://m3.material.io/whats-new-at-io26"), "https://m3.material.io/blog/whats-new-at-io26")

    def test_ci_lines(self):
        ci = {"url": "https://github.com/o/r/actions/runs/1", "updatedAt": "2026-12-10T06:20:00Z",
              "jobs": [{"name": "test", "conclusion": "success"}, {"name": "compose (pinned)", "conclusion": "success"},
                       {"name": "compose (newest)", "conclusion": "failure"}]}
        lines = "\n".join(w.ci_lines(ci, "1.5.0", "1.6.0-alpha02"))
        self.assertIn("[2026-12-10](https://github.com/o/r/actions/runs/1)", lines)
        self.assertIn("pinned material3 `1.5.0`: **success**", lines)
        self.assertIn("newest material3 `1.6.0-alpha02`: **failure**", lines)
        self.assertEqual(w.ci_lines({}, "1.5.0", None), ["No completed CI run on `main` yet."])

    def test_pinned_version_is_read_from_gradle(self):
        self.assertRegex(w.pinned_material3(Path(__file__).resolve().parent.parent), r"^\d+\.\d+\.\d+")


if __name__ == "__main__":
    unittest.main()
