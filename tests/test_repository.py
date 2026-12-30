import os
from pathlib import Path
import re
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ("stylefusion", "stylegallery")
LINK = re.compile(r"\]\(([^)\s]+)\)")
PRIVATE = re.compile(r"/Users/[a-z]|/home/[a-z]|\.ts\.net|sk-[A-Za-z0-9]{20}|gh[pousr]_[A-Za-z0-9]{20}")


def anchors(text):
    slugs = set()
    for title in re.findall(r"^#+ (.+)$", text, re.M):
        slugs.add(re.sub(r"[^\w\- ]", "", title.lower()).strip().replace(" ", "-"))
    return slugs


class RepositoryTest(unittest.TestCase):
    def test_local_links_and_anchors(self):
        for source in ROOT.rglob("*.md"):
            for link in LINK.findall(source.read_text(encoding="utf-8")):
                if "://" in link:
                    continue
                path, _, anchor = link.partition("#")
                target = (source.parent / path).resolve() if path else source
                with self.subTest(source=source.name, link=link):
                    self.assertTrue(target.exists())
                    if anchor:
                        self.assertIn(anchor, anchors(target.read_text(encoding="utf-8")))

    def test_skill_frontmatter(self):
        for name in SKILLS:
            head = (ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8").split("---")[1]
            self.assertIn(f"name: {name}\n", head)
            self.assertIn("description: ", head)

    def test_version_matches_changelog(self):
        version = (ROOT / "skills/stylefusion/VERSION").read_text(encoding="utf-8").strip()
        self.assertIn(f"## {version} ", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"))

    def test_no_private_paths_or_tokens(self):
        for path in ROOT.rglob("*"):
            if path.suffix in {".md", ".py", ".sh", ".yaml"}:
                self.assertIsNone(PRIVATE.search(path.read_text(encoding="utf-8")), path)

    def test_install_copies_once_and_never_overwrites(self):
        for host, variable in (("codex", "CODEX_HOME"), ("claude", "CLAUDE_CONFIG_DIR")):
            with self.subTest(host=host), tempfile.TemporaryDirectory() as home:
                env = {**os.environ, variable: home}
                run = lambda: subprocess.run(["sh", str(ROOT / "install.sh"), host], env=env, capture_output=True)
                self.assertEqual(run().returncode, 0)
                marker = Path(home, "skills", "stylefusion", "SKILL.md")
                self.assertTrue(marker.exists())
                self.assertTrue(Path(home, "skills", "stylegallery", "references", "ux-qa-har.md").exists())
                marker.write_text("edited", encoding="utf-8")
                self.assertEqual(run().returncode, 1)
                self.assertEqual(marker.read_text(encoding="utf-8"), "edited")


if __name__ == "__main__":
    unittest.main()
