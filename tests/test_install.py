import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class Installation(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.project = Path(tmp.name) / "한글 project"
        self.project.mkdir()
        self.repo = Path(tmp.name) / "package"
        root = Path(__file__).resolve().parents[1]
        for name in ("scripts", "skills"):
            shutil.copytree(root / name, self.repo / name)
        shutil.copy(root / "VERSION", self.repo)
        self.base = self.project / ".agents/skills"
        self.role = self.base / "reviewer/SKILL.md"

    def cli(self, *args, code=0):
        result = subprocess.run([sys.executable, "-X", "utf8", self.repo / "scripts/install.py",
                                 "--project", self.project, *args], cwd=self.project,
                                capture_output=True)
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        return result.stdout

    def test_preview(self):
        self.cli("--dry-run")
        self.cli("--check", code=1)
        self.assertFalse(self.base.exists())

    def test_direct_roles_and_mirror(self):
        self.cli("--kiro")
        self.cli("--kiro", "--check")
        for name in ("planner", "implementer", "reviewer"):
            for folder in (".agents", ".kiro"):
                base = self.project / folder / "skills"
                skill = (base / name / "SKILL.md").read_text(encoding="utf-8")
                for ref in ("principles", "verification", "handoff", "workflow", "pstack"):
                    self.assertIn("../j-mode/references/" + ref + ".md", skill)
        self.assertFalse((self.project / "Plan.md").exists())

    def test_reinstall(self):
        self.cli()
        before = self.role.stat().st_mtime_ns
        self.cli()
        self.assertEqual(before, self.role.stat().st_mtime_ns)

    def test_existing_project(self):
        policy = self.project / "AGENTS.md"
        policy.write_bytes(b"local")
        other = self.base / "other/SKILL.md"
        other.parent.mkdir(parents=True)
        other.write_bytes(b"keep")
        self.cli()
        self.assertEqual(policy.read_bytes(), b"local")
        self.assertEqual(other.read_bytes(), b"keep")

    def test_conflict_prevents_partial_install(self):
        self.role.parent.mkdir(parents=True)
        self.role.write_bytes(b"mine")
        self.cli("--update", code=1)
        self.assertFalse((self.base / "planner").exists())
        self.assertEqual(self.role.read_bytes(), b"mine")

    def test_update(self):
        self.cli()
        source = self.repo / "skills/reviewer/SKILL.md"
        source.write_bytes(source.read_bytes() + b"\nnew\n")
        self.cli("--check", code=1)
        self.cli("--update")
        self.assertEqual(source.read_bytes(), self.role.read_bytes())
        self.role.write_bytes(b"edited")
        self.cli("--update", code=1)
        self.assertEqual(self.role.read_bytes(), b"edited")

    def test_missing_reference(self):
        self.cli()
        ref = self.base / "j-mode/references/workflow.md"
        ref.unlink()
        self.cli("--check", code=1)
        self.cli()
        self.assertTrue(ref.exists())

    def test_broken_source(self):
        (self.repo / "skills/j-mode/references/handoff.md").unlink()
        self.cli(code=1)
        self.assertFalse(self.base.exists())

    def test_optional_pstack_policy(self):
        self.cli("--kiro")
        for folder in (".agents", ".kiro"):
            base = self.project / folder / "skills"
            policy = base / "j-mode/references/pstack.md"
            self.assertIn("(references/pstack.md)", (base / "j-mode/SKILL.md").read_text(encoding="utf-8"))
            self.assertEqual(policy.read_bytes(), (self.repo / "skills/j-mode/references/pstack.md").read_bytes())
            self.assertFalse((base / "pstack").exists())
        policy.unlink()
        self.cli("--kiro", "--check", code=1)
        self.cli("--kiro", "--update")
        self.cli("--kiro", "--check")

    def test_broken_role_link(self):
        skill = self.repo / "skills/reviewer/SKILL.md"
        skill.write_bytes(skill.read_bytes().replace(b"references/pstack.md", b"references/missing.md"))
        self.cli(code=1)
        self.assertFalse(self.base.exists())

    def test_orchestration_entry_and_repair(self):
        self.cli("--kiro")
        for directory in (".agents", ".kiro"):
            base = self.project / directory / "skills/j-mode"
            rule = base / "references/orchestration.md"
            self.assertIn("(references/orchestration.md)", (base / "SKILL.md").read_text(encoding="utf-8"))
            self.assertEqual(rule.read_bytes(), (self.repo / "skills/j-mode/references/orchestration.md").read_bytes())
            rule.unlink()
        self.cli("--kiro", "--check", code=1)
        self.cli("--kiro", "--update")
        self.cli("--kiro", "--check")
