"""Check the metadata-only IE catalog without installing game resources."""
import hashlib
import json
from pathlib import Path
import re
import unittest


BUNDLE = Path(__file__).resolve().parents[1] / "skills/block-asset-design"
STYLE = BUNDLE / "styles/immersive-engineering"
RESOURCES = STYLE / "resources"


@unittest.skipUnless(STYLE.exists(), "可选的 Immersive Engineering 资料未安装")
class ImmersiveEngineeringTests(unittest.TestCase):
    def test_metadata_only_distribution(self):
        expected = {"INDEX.md", "NOTICE.md", "catalog.json", "LICENSE.IE.txt", "provenance.json"}
        paths = list(RESOURCES.rglob("*"))
        self.assertFalse(any(path.is_symlink() for path in paths))
        self.assertEqual({p.relative_to(RESOURCES).as_posix() for p in paths if p.is_file()}, expected)
        provenance = json.loads((RESOURCES / "provenance.json").read_text(encoding="utf-8"))
        self.assertEqual(set(provenance["included_files"]), expected)
        self.assertEqual(provenance["asset_status"], "not-included")
        for path in STYLE.rglob("*.md"):
            text = path.read_text(encoding="utf-8").lower()
            self.assertNotIn("<img", text, path)
            self.assertNotIn("![", text, path)

    def test_fixed_source_metadata_is_preserved(self):
        expected = {
            "catalog.json": "928a635820279bfd3ff08d093c9235bd627faff3194eae0b7f32825a5f0c7777",
            "LICENSE.IE.txt": "1cfd83b717bae58527751de2d494e8d0f4c8c8124049dbc521ee66569bd4a5a1",
        }
        for name, digest in expected.items():
            with self.subTest(name=name):
                self.assertEqual(hashlib.sha256((RESOURCES / name).read_bytes()).hexdigest(), digest)

    def test_index_and_style_examples_resolve_to_catalog(self):
        catalog = json.loads((RESOURCES / "catalog.json").read_text(encoding="utf-8"))
        index = (RESOURCES / "INDEX.md").read_text(encoding="utf-8")
        rows = re.findall(r"(?m)^\| `([^`]+)` \| (.+?) \|$", index)
        entries = [(e["id"], e["label"]) for e in catalog["entries"]]
        self.assertCountEqual(rows, entries)
        examples = STYLE / "examples.md"
        references = re.findall(r"`([a-z][a-z0-9_]+)`", examples.read_text(encoding="utf-8"))
        self.assertTrue(references)
        self.assertFalse(set(references) - {key for key, label in entries})


if __name__ == "__main__":
    unittest.main()
