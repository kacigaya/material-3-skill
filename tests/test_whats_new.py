"""Tests for tools/whats_new.py. Run: python3 -m unittest discover -s tests -v"""
import datetime
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import whats_new as w

TEMPLATE = (ROOT / "tools" / "whats_new.html").read_text()


def sample(**overrides):
    data = {
        "today": datetime.date(2026, 12, 10), "days": 30, "pinned": "1.5.0", "newest_m3": "1.6.0-alpha02",
        "ci": {"url": "https://github.com/o/r/actions/runs/1", "updatedAt": "2026-12-10T06:20:00Z",
               "jobs": [{"name": "test", "conclusion": "success"}, {"name": "compose (pinned)", "conclusion": "success"},
                        {"name": "compose (newest)", "conclusion": "failure"}]},
        "versions": [{"name": "material3", "stable": "1.5.0", "newest": "1.6.0-alpha02"},
                     {"name": "material3-adaptive", "stable": None, "newest": None}],
        "release": {"version": "1.6.0-alpha02", "date": "December 02, 2026", "url": "https://x/#1.6.0-alpha02",
                    "sections": [("API Changes", ["Added `List<T>` support <img src=x onerror=alert(1)>"])]},
        "earlier": [("1.5.0", "Nov 18 2026", "https://x/#1.5.0")],
        "pages": [("components/buttons", [("2026-12-08", "https://m3.material.io/components/buttons/specs"),
                                          ("2026-12-08", "https://m3.material.io/components/buttons/overview")])],
        "posts": [("2026-11-18", "https://m3.material.io/blog/compose-material-3-is-stable")],
    }
    data.update(overrides)
    return data


class WhatsNewTest(unittest.TestCase):
    def test_maven_versions(self):
        xml = "".join(f"<version>{v}</version>" for v in ["1.4.0", "1.5.0-rc01", "1.5.0", "1.6.0-alpha02", "1.6.0-alpha10"])
        self.assertEqual(w.maven_versions(xml), ("1.5.0", "1.6.0-alpha10"))
        self.assertEqual(w.maven_versions("<version>1.0.0-alpha01</version>"), (None, "1.0.0-alpha01"))

    def test_release_entries_keep_material3_and_parse_dates(self):
        page = ('<h3 id="1.6.0-alpha02">Version 1.6.0-alpha02</h3><p>December 02, 2026</p>'
                '<p><code>androidx.compose.material3:material3-*:1.6.0-alpha02</code> is released.</p>'
                '<h4>API Changes</h4><ul><li>Added <code>Shapes.full</code>.</li></ul>'
                '<h3 id="1.0.0-alpha07">Version 1.0.0-alpha07</h3><p>May 1, 2024</p>'
                '<p>androidx.compose.material3:material3-adaptive-navigation-suite:1.0.0-alpha07 is released.</p>'
                '<h3 id="1.5.0">Version 1.5.0</h3><p>Nov 18 2026</p>'
                '<p>androidx.compose.material3:material3-*:1.5.0 is released.</p>')
        entries = w.release_entries(page)
        self.assertEqual([(v, d) for v, d, _ in entries], [("1.6.0-alpha02", "December 02, 2026"), ("1.5.0", "Nov 18 2026")])
        self.assertEqual(w.split_sections(w.to_markdown(entries[0][2])), [("API Changes", ["Added `Shapes.full`."])])

    def test_markdown_sections(self):
        md = w.to_markdown("<p>Intro</p><p><strong>Bug Fixes</strong></p><ul><li><p>a</p></li><li>b <code>List&lt;T&gt;</code></li></ul>")
        self.assertEqual(w.split_sections(md), [("Bug Fixes", ["a", "b `List<T>`"])])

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

    def test_html_escapes_remote_text(self):
        page = w.render_html(sample(), TEMPLATE, "<svg></svg>")
        self.assertIn("<code>List&lt;T&gt;</code>", page)
        self.assertIn("&lt;img src=x onerror=alert(1)&gt;", page)
        self.assertNotIn("<img src=x", page)
        self.assertNotIn("<!--MAIN-->", page)

    def test_html_shows_states_and_fallbacks(self):
        page = w.render_html(sample(), TEMPLATE, "<svg></svg>")
        self.assertIn("Failed · Kotlin snippets", page)
        self.assertIn("unavailable", page)
        self.assertIn('href="https://m3.material.io/components/buttons/overview"', page)
        empty = w.render_html(sample(ci=None, release=None, pages=None, posts=None), TEMPLATE, "<svg></svg>")
        self.assertIn("No completed CI run", empty)
        self.assertIn("Release notes unavailable", empty)
        self.assertIn("Sitemap unavailable", empty)

    def test_llms_markdown(self):
        md = w.render_markdown(sample())
        self.assertTrue(md.startswith("# Material 3 Expressive watch\n\n> "))
        self.assertIn("- Added `List<T>` support", md)
        self.assertIn("newest material3 `1.6.0-alpha02`: **failure**", md)
        self.assertIn("- [1.5.0](https://x/#1.5.0) Nov 18 2026", md)
        self.assertIn("[Compose material 3 is stable](https://m3.material.io/blog/compose-material-3-is-stable)", md)

    def test_ci_lines(self):
        ci = sample()["ci"]
        lines = "\n".join(w.ci_lines(ci, "1.5.0", "1.6.0-alpha02"))
        self.assertIn("[2026-12-10](https://github.com/o/r/actions/runs/1)", lines)
        self.assertIn("pinned material3 `1.5.0`: **success**", lines)
        self.assertEqual(w.ci_lines({}, "1.5.0", None), ["No completed CI run on `main` yet."])

    def test_update_newest_versions(self):
        self.assertEqual(w.update_newest("| 1.5.0 stable. Newest: 1.6.0-alpha03 |", "1.6.0-beta01"), "| 1.5.0 stable. Newest: 1.6.0-beta01 |")
        row = "| `androidx.compose.material3.adaptive:adaptive` (posture) | 1.3.0 | 1.4.0-alpha03 |"
        self.assertEqual(w.update_adaptive(row, "1.4.0-alpha04"), row.replace("alpha03", "alpha04"))
        for update in (w.update_newest, w.update_adaptive):
            with self.assertRaises(SystemExit):
                update("no version", "1.6.0")

    def test_add_release_notes_once_and_only_after_pinned(self):
        def body(text):
            return f"<h4>API Changes</h4><ul><li>{text} (<a>I2fc70</a>, <a>b/1</a>)</li></ul>"
        entries = [("1.6.0-alpha03", "December 16, 2026", body(r"Added \\1")), ("1.6.0-alpha02", "December 02, 2026", body("Known")),
                   ("1.5.0", "Nov 18 2026", body("Old"))]
        md = "## A\n\nSources: a\n\n## 1.6.0-alpha changes\n\n1.6.0-alpha02 (2026-12-02):\n- Known\n\nSources: b\n"
        out = w.add_release_notes(md, entries, "1.5.0")
        self.assertEqual(out, md.replace("Sources: b", "1.6.0-alpha03 (December 16, 2026):\n- Added \\\\1\n\nSources: b"))
        self.assertEqual(w.add_release_notes(out, entries, "1.5.0"), out)

    def test_pinned_version_is_read_from_gradle(self):
        self.assertRegex(w.pinned_material3(ROOT), r"^\d+\.\d+\.\d+")


if __name__ == "__main__":
    unittest.main()
