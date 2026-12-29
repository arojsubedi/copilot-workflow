"""Exercise distribution metadata with a YAML parser, without invoking a model."""

import hashlib
import re
import unittest
from pathlib import Path
from urllib.parse import urlsplit

import yaml

import setup as workflow

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"


class Content(unittest.TestCase):
    def test_local_markdown_links(self):
        paths = [ROOT / "README.md"]
        for folder in ("docs", "instructions", "skills"):
            paths.extend((ROOT / folder).rglob("*.md"))
        for path in paths:
            for link in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
                url = urlsplit(link)
                if url.scheme:
                    continue
                target = (path.parent / url.path).resolve()
                with self.subTest(path=path, link=link):
                    self.assertTrue(target.is_relative_to(ROOT) and target.exists())
                    if path.is_relative_to(SKILLS):
                        self.assertIn(
                            target.relative_to(SKILLS).as_posix(), workflow.FILES
                        )

    def test_metadata_and_invocations_resolve_to_installed_skills(self):
        names = set()
        for path in SKILLS.glob("*/SKILL.md"):
            text = path.read_text(encoding="utf-8")
            first, header, body = re.split(
                r"^---\s*$", text, maxsplit=2, flags=re.MULTILINE
            )
            self.assertFalse(first.strip())
            self.assertTrue(body.strip())
            fields = yaml.safe_load(header)
            name = fields["name"]
            self.assertRegex(name, r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
            self.assertEqual(name, path.parent.name)
            self.assertIsInstance(fields["description"], str)
            self.assertTrue(fields["description"].strip())
            names.add(name)
        self.assertEqual(names, set(workflow.SKILLS))
        for file in ("instructions/AGENTS.md", "README.md"):
            text = (ROOT / file).read_text(encoding="utf-8")
            for name in re.findall(r"\$([a-z][a-z0-9-]*)", text):
                self.assertIn(name, names)

    def test_tutor_integrity_and_explicit_invocation(self):
        folder = SKILLS / "socratic-tutor"
        for file, expected in {
            "SKILL.md": "9190b68440ad99be4d865c63b87939f23a362efac0776c5a67c93d1498bb5e37",
            "LICENSE.md": "92cd3e89e1331afd684eef3d4e98c3e53259f572cc57667b63da223f61ecbc84",
        }.items():
            self.assertEqual(
                hashlib.sha256((folder / file).read_bytes()).hexdigest(), expected
            )
        policy = yaml.safe_load(
            (folder / "agents/openai.yaml").read_text(encoding="utf-8")
        )
        self.assertIs(policy["policy"]["allow_implicit_invocation"], False)
