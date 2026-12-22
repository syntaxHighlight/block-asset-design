"""Exercise the installed knowledge package without its source checkout."""
from pathlib import Path
import re
import shutil
import tempfile
import unittest


SKILLS = Path(__file__).resolve().parents[1] / "skills"
BUNDLE = SKILLS / "block-asset-design"


class SkillBundleTests(unittest.TestCase):
    def test_single_documentation_skill(self):
        entry = BUNDLE / "SKILL.md"
        self.assertEqual(list(SKILLS.rglob("SKILL.md")), [entry])
        header = entry.read_text(encoding="utf-8").split("---", 2)[1]
        self.assertRegex(header, r"(?m)^name: block-asset-design$")
        self.assertRegex(header, r"(?m)^description: \S")
        for path in BUNDLE.rglob("*"):
            self.assertFalse(path.is_symlink(), path)
            if path.is_file() and not path.name.startswith("."):
                self.assertIn(path.suffix, {".md", ".json", ".txt"}, path)

    def test_core_installs_without_styles(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve() / BUNDLE.name
            shutil.copytree(BUNDLE, root, ignore=shutil.ignore_patterns("styles"))
            self.check_documentation(root, "SKILL.md")

    def test_each_style_stands_alone(self):
        for style in (BUNDLE / "styles").glob("*"):
            if style.name.startswith("."):
                continue
            with self.subTest(style=style.name):
                self.assertTrue(style.is_dir(), style)
                self.check_documentation(style, "style.md")

    def check_documentation(self, root, entry):
        pending = [root / entry]
        visited = set()
        while pending:
            document = pending.pop()
            if document in visited:
                continue
            visited.add(document)
            text = document.read_text(encoding="utf-8")
            for target in re.findall(r"\]\(([^)]+)\)", text):
                if target.startswith(("https://", "http://", "#")):
                    continue
                path = (document.parent / target.split("#", 1)[0]).resolve()
                self.assertTrue(path.is_relative_to(root), (document, target))
                self.assertTrue(path.is_file(), (document, target))
                if path.suffix == ".md":
                    pending.append(path)
        self.assertEqual(visited, set(root.rglob("*.md")))


if __name__ == "__main__":
    unittest.main()
