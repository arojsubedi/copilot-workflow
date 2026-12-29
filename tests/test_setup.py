"""Exercise the CLI against disposable copies, including failure paths."""

import codecs
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import setup as workflow

ROOT = Path(__file__).resolve().parents[1]


def put(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def snapshot(root):
    return {
        path.relative_to(root): (path.read_bytes(), path.stat().st_mtime_ns)
        if path.is_file()
        else None
        for path in root.rglob("*")
    }


class Lifecycle(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name).resolve()
        self.source = self.base / "distribution"
        self.home = self.base / "test home \u03bb"
        self.codex = self.home / ".codex"
        self.instructions = self.codex / "AGENTS.md"
        self.record = self.codex / "personal-workflow.json"
        self.skills = self.home / ".agents/skills"
        self.skill = self.skills / "project-spec/SKILL.md"
        self.defaults = self.source / "instructions/AGENTS.md"
        self.spec = self.source / "skills/project-spec/SKILL.md"
        shutil.copytree(ROOT / "skills", self.source / "skills")
        for source in (self.defaults, self.source / "setup.py"):
            source.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / source.relative_to(self.source), source)

    def cli(self, action, expected=0, *, explicit=True):
        alt = self.home / "custom"
        env = dict(
            os.environ,
            CODEX_HOME=str(alt),
            USERPROFILE=str(self.home),
            HOME=str(self.home),
        )
        cmd = [sys.executable, str(self.source / "setup.py"), action]
        if explicit:
            cmd.extend(["--home", str(self.home)])
        result = subprocess.run(
            cmd, cwd=self.base, env=env, capture_output=True, check=False
        )
        self.assertEqual(result.returncode, expected, (result.stdout, result.stderr))
        if expected == 2:
            self.assertTrue(result.stderr)
        return result

    def conflict(self, actions=("check", "install", "uninstall")):
        before = snapshot(self.home)
        for action in actions:
            self.cli(action, 2)
            self.assertEqual(snapshot(self.home), before)

    def test_fresh_install_repeat_check_remove_reinstall(self):
        self.cli("check", 1)
        self.cli("uninstall")
        self.assertFalse(self.home.exists())
        self.cli("install")
        self.assertIn(
            self.defaults.read_text(encoding="utf-8").encode(),
            self.instructions.read_bytes(),
        )
        for name in workflow.FILES:
            self.assertEqual(
                (self.source / "skills" / name).read_bytes(),
                (self.skills / name).read_bytes(),
            )
        self.assertTrue(self.record.is_file())
        self.assertFalse((self.home / "custom").exists())
        before = snapshot(self.home)
        self.cli("install")
        self.cli("check")
        self.assertEqual(snapshot(self.home), before)
        self.cli("uninstall")
        self.cli("uninstall")
        self.assertFalse(any(p.is_file() for p in self.home.rglob("*")))
        self.cli("install")
        self.cli("check")

    def test_surrounding_bytes_and_unrelated_files_survive_real_update(self):
        old = codecs.BOM_UTF8 + b"# Personal\r\nKeep this."
        put(self.instructions, old)
        others = {
            self.codex / "config.toml": b"[features]\n",
            self.codex / "agents/mine.toml": b"private",
            self.home / ".agents/skills/other/SKILL.md": b"other",
            self.home / ".copilot/copilot-instructions.md": b"legacy",
        }
        for path, data in others.items():
            put(path, data)
        self.cli("install")
        extra = b"\r\nNew personal preference\r\n"
        put(self.instructions, self.instructions.read_bytes() + extra)
        self.cli("check")
        put(self.defaults, codecs.BOM_UTF8 + b"# Revision\r\n")
        put(self.spec, self.spec.read_bytes() + b"\r\nMore guidance.\r\n")
        before = snapshot(self.home)
        self.cli("check", 1)
        self.assertEqual(snapshot(self.home), before)
        self.cli("install")
        self.cli("check")
        self.assertIn(b"# Revision\n", self.instructions.read_bytes())
        self.assertEqual(self.skill.read_bytes(), self.spec.read_bytes())
        self.cli("uninstall")
        self.assertEqual(self.instructions.read_bytes(), old + extra)
        for path, data in others.items():
            self.assertEqual(path.read_bytes(), data)

    def test_custom_codex_home_does_not_move_user_skills(self):
        self.cli("install", explicit=False)
        self.assertTrue((self.home / "custom/AGENTS.md").exists())
        self.assertFalse(self.codex.exists())
        self.assertTrue(self.skill.is_file())
        self.cli("check", explicit=False)
        self.cli("uninstall", explicit=False)
        self.assertFalse(self.skill.exists())

    def test_empty_existing_file_is_restored(self):
        put(self.instructions, b"")
        self.cli("install")
        self.cli("uninstall")
        self.assertEqual(self.instructions.read_bytes(), b"")

    def test_unmanaged_skill_even_if_identical_is_never_adopted(self):
        put(self.skill, self.spec.read_text(encoding="utf-8").encode())
        self.conflict(("check", "install"))
        self.cli("uninstall")
        self.assertTrue(self.skill.exists())

    def test_local_skill_edit_blocks_every_write(self):
        self.cli("install")
        put(self.defaults, b"new version")
        put(self.skill, b"local change")
        self.conflict()

    def test_deep_conflict_blocks_all_changes(self):
        policy = self.skills / "socratic-tutor/agents/openai.yaml"
        put(policy, b"private")
        self.conflict(("install", "check"))
        policy.unlink()
        self.cli("install")
        put(policy, b"edited")
        put(self.spec, b"changed upstream")
        self.conflict()

    def test_nested_update_repair_and_unmanaged_neighbors(self):
        neighbor = self.skills / "project-spec/references/notes.md"
        put(neighbor, b"personal")
        put(self.source / "skills/verify/private.txt", b"never ship")
        self.cli("install")
        self.assertFalse((self.skills / "verify/private.txt").exists())
        example = Path("project-spec/references/example.md")
        put(self.source / "skills" / example, b"new example\n")
        license_file = self.skills / "socratic-tutor/LICENSE.md"
        license_file.unlink()
        self.cli("check", 1)
        self.cli("install")
        self.assertEqual((self.skills / example).read_bytes(), b"new example\n")
        self.assertTrue(license_file.exists())
        self.cli("check")
        self.cli("uninstall")
        self.assertEqual(neighbor.read_bytes(), b"personal")

    def single_skill_install(self):
        block = workflow.BEGIN + b"\n# My defaults\n" + workflow.TRAILER
        put(self.instructions, block + b"my own instructions")
        put(self.skill, b"installed spec")
        state = {
            "instructions": workflow.digest(block),
            "skill": workflow.digest(self.skill.read_bytes()),
            "had_file": True,
        }
        put(self.record, json.dumps(state).encode())

    def test_single_skill_update_is_read_only_until_install(self):
        self.single_skill_install()
        before = snapshot(self.home)
        self.cli("check", 1)
        self.assertEqual(snapshot(self.home), before)
        self.cli("install")
        self.cli("check")
        state = json.loads(self.record.read_bytes())
        self.assertEqual(state["files"].keys(), set(workflow.FILES))
        self.assertEqual(self.skill.read_bytes(), self.spec.read_bytes())
        self.cli("uninstall")
        self.assertEqual(self.instructions.read_bytes(), b"my own instructions")

    def test_single_skill_removal_leaves_independent_tutor(self):
        self.single_skill_install()
        tutor = self.skills / "socratic-tutor/SKILL.md"
        put(tutor, b"standalone")
        self.conflict(("check", "install"))
        self.cli("uninstall")
        self.assertEqual(tutor.read_bytes(), b"standalone")
        self.assertFalse(self.skill.exists())

    def test_upgrade_never_adopts_local_edits(self):
        self.single_skill_install()
        put(self.skill, b"customized")
        self.conflict()

    def test_edited_missing_or_duplicate_markers_cannot_replace_user_text(self):
        self.cli("install")
        original = self.instructions.read_bytes()
        for damaged in (original.replace(b"\n", b"\r\n"), b"replaced", original * 2):
            put(self.instructions, damaged)
            self.conflict()

    def test_missing_destinations_can_be_repaired(self):
        self.cli("install")
        self.skill.unlink()
        self.instructions.unlink()
        self.cli("check", 1)
        self.cli("install")
        self.cli("check")

    def test_override_detected_but_does_not_prevent_removal(self):
        self.cli("install")
        override = self.codex / "AGENTS.override.md"
        put(override, b"temporary")
        self.conflict(("check", "install"))
        self.cli("uninstall")
        self.assertEqual(override.read_bytes(), b"temporary")

    def test_forged_or_missing_record_cannot_claim_unrelated_files(self):
        self.cli("install")
        victim = self.home / "mine"
        put(victim, b"precious")
        state = json.loads(self.record.read_bytes())
        for key in ("../../mine", str(victim), "other/SKILL.md", "verify/../private"):
            tampered = {**state["files"], key: workflow.digest(victim.read_bytes())}
            put(self.record, json.dumps({**state, "files": tampered}).encode())
            self.conflict()
        for bad in (b"{", b"{}", json.dumps({**state, "version": 3}).encode()):
            put(self.record, bad)
            self.conflict()
        self.record.unlink()
        self.conflict(("check", "install"))
        self.cli("uninstall")
        self.assertEqual(victim.read_bytes(), b"precious")
        self.assertTrue(self.instructions.exists())

    def test_bad_parent_and_linked_destination_block_install(self):
        put(self.home / ".agents", b"a file")
        self.conflict(("check", "install"))
        with patch.object(Path, "is_junction", lambda p: p == self.codex):
            self.codex.mkdir()
            with self.assertRaisesRegex(ValueError, "linked"):
                workflow.manage("install", self.home, self.codex)
        self.assertFalse(self.instructions.exists())

    def test_removal_works_when_sources_are_missing(self):
        self.cli("install")
        self.spec.unlink()
        self.cli("install", 2)
        self.cli("uninstall")
        self.assertFalse(self.instructions.exists())

    def test_incomplete_record_cannot_strip_tutor_policy_or_license(self):
        self.cli("install")
        state = json.loads(self.record.read_bytes())
        del state["files"]["socratic-tutor/SKILL.md"]
        put(self.record, json.dumps(state).encode())
        self.conflict()

    def assert_record_failure_rolls_back(self):
        def contents():
            return {p: p.read_bytes() for p in self.home.rglob("*") if p.is_file()}

        before = contents()
        real_replace = os.replace

        def fail_record(src, dst):
            if dst == self.record:
                raise OSError("busy")
            real_replace(src, dst)

        with (
            patch.object(workflow, "SOURCE", self.source),
            patch.object(os, "replace", fail_record),
            self.assertRaisesRegex(OSError, "busy"),
        ):
            workflow.manage("install", self.home, self.codex)
        self.assertEqual(contents(), before)
        self.cli("install")
        self.cli("check")

    def test_record_failure_rolls_back_all_writes_and_cleans_temps(self):
        put(self.instructions, b"private")
        self.assert_record_failure_rolls_back()

    def test_failed_update_restores_prior_instructions_skills_and_record(self):
        put(self.instructions, b"private")
        self.cli("install")
        put(self.defaults, b"updated defaults")
        put(self.spec, b"updated spec")
        put(self.source / "skills/verify/SKILL.md", b"updated verification")
        self.assert_record_failure_rolls_back()
        self.cli("uninstall")
        self.assertEqual(self.instructions.read_bytes(), b"private")
