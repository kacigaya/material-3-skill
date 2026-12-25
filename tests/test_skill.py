"""Checks for the skills in skills/ and the README. Run: python3 -m unittest discover -s tests -v"""
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = {p.parent.name: p.parent for p in sorted((ROOT / "skills").glob("*/SKILL.md"))}
MIN_SNIPPETS = {"material-3-expressive": 40, "kit-compose": 11}
EXTRACT = ROOT / "tools" / "extract_snippets.py"


def slug(heading):
    h = re.sub(r"[`*_]", "", heading.strip().lower())
    return re.sub(r"[^\w\- ]", "", h).replace(" ", "-")


def prose(md):
    return re.sub(r"```.*?```", "", md.read_text(encoding="utf-8"), flags=re.S)


class SkillTest(unittest.TestCase):
    def test_every_skill_is_checked(self):
        self.assertEqual(set(SKILLS), set(MIN_SNIPPETS))

    def test_frontmatter(self):
        for name, skill in SKILLS.items():
            with self.subTest(skill=name):
                head = (skill / "SKILL.md").read_text(encoding="utf-8").split("---")[1]
                self.assertRegex(head, rf"(?m)^name: {name}$")
                self.assertRegex(head, r"(?m)^description: \S.{40,}$")
                self.assertNotRegex(head, r"(?m)^description: (?![\"']).*:(?: |$)", "a colon and space in an unquoted value is invalid YAML")
                self.assertRegex(head, r"(?m)^  author: Gaya KACI$")

    def test_relative_links_and_anchors_resolve(self):
        for name, skill in SKILLS.items():
            with self.subTest(skill=name):
                anchors = {md.resolve(): {slug(h) for h in re.findall(r"^#{1,6} (.+)$", prose(md), re.M)} for md in skill.rglob("*.md")}
                broken = []
                for md in sorted(skill.rglob("*.md")):
                    for a, b in re.findall(r"\]\(([^)\s]+)\)|(?<![\w/])(\.\.?/[\w./-]+\.md(?:#[\w-]+)?)", prose(md)):
                        target = a or b
                        if target.startswith(("http", "mailto:")):
                            continue
                        path, _, frag = target.partition("#")
                        dest = (md.parent / path).resolve() if path else md.resolve()
                        if dest not in anchors and not dest.exists():
                            broken.append(f"{md.relative_to(skill)}: missing file {target}")
                        elif frag and dest in anchors and frag.lower() not in anchors[dest]:
                            broken.append(f"{md.relative_to(skill)}: missing anchor {target}")
                self.assertEqual(broken, [])

    def test_every_section_cites_sources(self):
        for name, skill in SKILLS.items():
            with self.subTest(skill=name):
                missing = []
                for md in sorted((skill / "references").rglob("*.md")):
                    if md.parent.name in ("tokens", "checklists") or md.name == "sources.md":
                        continue
                    for section in re.split(r"(?m)^## ", prose(md))[1:]:
                        if "Sources:" not in section and "Source:" not in section:
                            missing.append(f"{md.relative_to(skill)}: {section.splitlines()[0]}")
                self.assertEqual(missing, [])

    def test_snippets_extract(self):
        for name, skill in SKILLS.items():
            with self.subTest(skill=name):
                with tempfile.TemporaryDirectory() as tmp:
                    run = subprocess.run([sys.executable, "-I", str(EXTRACT), str(skill / "references"), tmp], capture_output=True, text=True, timeout=60)
                    self.assertEqual(run.returncode, 0, run.stderr)
                    files = list(Path(tmp).glob("*.kt"))
                    self.assertGreaterEqual(len(files), MIN_SNIPPETS[name])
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
