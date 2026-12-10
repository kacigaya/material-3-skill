"""Checks for skills/material-3-expressive and the README. Run: python3 -m unittest discover -s tests -v"""
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "material-3-expressive"
EXTRACT = ROOT / "tools" / "extract_snippets.py"


def slug(heading):
    h = re.sub(r"[`*_]", "", heading.strip().lower())
    return re.sub(r"[^\w\- ]", "", h).replace(" ", "-")


def prose(md):
    return re.sub(r"```.*?```", "", md.read_text(encoding="utf-8"), flags=re.S)


class SkillTest(unittest.TestCase):
    def test_frontmatter(self):
        head = (SKILL / "SKILL.md").read_text(encoding="utf-8").split("---")[1]
        self.assertRegex(head, r"(?m)^name: material-3-expressive$")
        self.assertRegex(head, r"(?m)^description: \S.{40,}$")
        self.assertRegex(head, r"(?m)^  author: Gaya KACI$")

    def test_relative_links_and_anchors_resolve(self):
        anchors = {md.resolve(): {slug(h) for h in re.findall(r"^#{1,6} (.+)$", prose(md), re.M)} for md in SKILL.rglob("*.md")}
        broken = []
        for md in sorted(SKILL.rglob("*.md")):
            for a, b in re.findall(r"\]\(([^)\s]+)\)|(?<![\w/])(\.\.?/[\w./-]+\.md(?:#[\w-]+)?)", prose(md)):
                target = a or b
                if target.startswith(("http", "mailto:")):
                    continue
                path, _, frag = target.partition("#")
                dest = (md.parent / path).resolve() if path else md.resolve()
                if dest not in anchors and not dest.exists():
                    broken.append(f"{md.relative_to(SKILL)}: missing file {target}")
                elif frag and dest in anchors and frag.lower() not in anchors[dest]:
                    broken.append(f"{md.relative_to(SKILL)}: missing anchor {target}")
        self.assertEqual(broken, [])

    def test_every_section_cites_sources(self):
        missing = []
        for md in sorted((SKILL / "references").rglob("*.md")):
            if md.parent.name in ("tokens", "checklists") or md.name == "sources.md":
                continue
            for section in re.split(r"(?m)^## ", prose(md))[1:]:
                if "Sources:" not in section and "Source:" not in section:
                    missing.append(f"{md.relative_to(SKILL)}: {section.splitlines()[0]}")
        self.assertEqual(missing, [])

    def test_snippets_extract(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = subprocess.run([sys.executable, "-I", str(EXTRACT), str(SKILL / "references"), tmp], capture_output=True, text=True, timeout=60)
            self.assertEqual(run.returncode, 0, run.stderr)
            files = list(Path(tmp).glob("*.kt"))
            self.assertGreaterEqual(len(files), 40)
            for f in files:
                self.assertIn("package snippets.", f.read_text(encoding="utf-8"))

    def test_readme_images_exist_in_both_themes(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        refs = set(re.findall(r"assets/readme/(?:light|dark)/([\w.-]+\.svg)", readme))
        self.assertTrue(refs)
        missing = [f"{t}/{n}" for n in sorted(refs) for t in ("light", "dark") if not (ROOT / "assets" / "readme" / t / n).exists()]
        self.assertEqual(missing, [])


if __name__ == "__main__":
    unittest.main()
