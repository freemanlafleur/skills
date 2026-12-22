"""Exercise the public command against a disposable home and copy of the library."""

import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]


class InstallTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        folder = Path(tmp.name)
        self.home = folder / "sample home"
        self.repo = folder / "skills"
        self.home.mkdir()
        self.repo.mkdir()
        shutil.copyfile(ROOT / "install.py", self.repo / "install.py")
        for directory in ("t3-code", "dependency-sweep"):
            shutil.copytree(ROOT / directory, self.repo / directory)
        self.codex = self.home / ".agents/skills"
        self.claude = self.home / ".claude/skills"
        self.gemini = self.home / ".gemini/config/skills"
        self.state = self.home / ".local/state/t3-skills"

    def install(self, *args, code=0):
        result = subprocess.run(
            [sys.executable, "-I", str(self.repo / "install.py"), *args],
            cwd=self.home, env={**os.environ, "HOME": str(self.home)},
            text=True, capture_output=True,
        )
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)

    def test_clean_install_is_complete_repeatable_and_independent(self):
        self.install("--dry-run")
        self.install("--check", code=1)
        self.assertEqual(list(self.home.iterdir()), [])
        self.install()
        expected = [self.repo / "dependency-sweep", *(self.repo / "t3-code").iterdir()]
        for base in (self.codex, self.claude, self.gemini):
            for folder in expected:
                if not (folder / "SKILL.md").is_file():
                    continue
                for file in folder.rglob("*"):
                    if file.suffix in (".py", ".md", ".yaml"):
                        dest = base / folder.name / file.relative_to(folder)
                        self.assertEqual(dest.read_bytes(), file.read_bytes())
                        self.assertFalse(dest.is_symlink())
        before = {f: f.stat().st_mtime_ns for f in self.home.rglob("*") if f.is_file()}
        self.install()
        self.install("--check")
        self.assertEqual({f: f.stat().st_mtime_ns for f in before}, before)
        self.assertFalse((self.state / "backups").exists())

    def test_collision_blocks_every_provider_and_preserves_neighbors(self):
        old = self.claude / "crew/SKILL.md"
        old.parent.mkdir(parents=True)
        old.write_text("local skill")
        neighbor = old.with_name("personal.md")
        neighbor.write_text("private notes")
        self.install(code=2)
        self.assertFalse(self.codex.exists())
        self.assertFalse(self.state.exists())
        self.assertEqual(old.read_text(), "local skill")
        self.install("--replace", "crew")
        backup, = (self.state / "backups").glob("*/claude/crew/SKILL.md")
        self.assertEqual(backup.read_text(), "local skill")
        self.assertEqual(neighbor.read_text(), "private notes")
        self.install("--check")

    def test_upgrade_and_detect_local_drift(self):
        self.install("--provider", "antigravity", "crew")
        self.assertFalse(self.codex.exists())
        self.assertFalse((self.gemini / "council").exists())
        script = self.repo / "t3-code/crew/scripts/usage.py"
        dest = self.gemini / "crew/scripts/usage.py"
        original = dest.read_text()
        script.write_text(original + "\n# new version\n")
        self.install("--provider", "antigravity", "crew")
        self.assertEqual(dest.read_bytes(), script.read_bytes())
        dest.write_text("edited after install")
        self.install("crew", code=2)
        self.assertEqual(dest.read_text(), "edited after install")
        self.assertFalse(self.codex.exists())

    def test_legacy_linked_files_are_backed_up_before_writing(self):
        canonical, alias, hard = [root / "crew/SKILL.md" for root in
                                  (self.codex, self.claude, self.gemini)]
        for target in (canonical, alias, hard):
            target.parent.mkdir(parents=True)
        canonical.write_text("previous")
        alias.symlink_to(canonical)
        os.link(canonical, hard)
        self.install("--replace", "crew", "crew")
        backups = list((self.state / "backups").glob("*/*/crew/SKILL.md"))
        self.assertEqual(len(backups), 3)
        self.assertTrue(all(b.read_text() == "previous" for b in backups))
        self.assertFalse(canonical.samefile(hard))
        self.assertFalse(alias.is_symlink())
        self.install("--check", "crew")

    def test_unrecognized_links_block_even_explicit_replacement(self):
        path = self.gemini / "crew/SKILL.md"
        path.parent.mkdir(parents=True)
        unrelated = self.home / "mine"
        unrelated.write_text("untouched")
        path.symlink_to(unrelated)
        self.install("--replace", "crew", code=1)
        self.assertEqual(unrelated.read_text(), "untouched")
        path.unlink()
        path.parent.rmdir()
        path.parent.symlink_to(self.home, target_is_directory=True)
        self.install("--replace", "crew", code=1)
        self.assertFalse(self.codex.exists())
        self.assertFalse((self.home / "SKILL.md").exists())

    def test_matching_hard_links_are_detached(self):
        original = self.repo / "t3-code/crew/SKILL.md"
        dest = self.codex / "crew/SKILL.md"
        dest.parent.mkdir(parents=True)
        os.link(original, dest)
        self.install("crew")
        self.assertFalse(original.samefile(dest))
        self.install("--check", "crew")

    def test_filtered_install_cannot_change_linked_provider(self):
        target = self.codex / "crew/SKILL.md"
        link = self.claude / "crew/SKILL.md"
        target.parent.mkdir(parents=True)
        link.parent.mkdir(parents=True)
        target.write_text("custom crew")
        link.symlink_to(target)
        self.install("--provider", "codex", "--replace", "crew", "crew", code=1)
        self.assertEqual(link.read_text(), "custom crew")
        self.assertFalse(self.state.exists())

    def test_blocked_parent_prevents_partial_changes(self):
        obstacle = self.gemini / "crew/scripts"
        obstacle.parent.mkdir(parents=True)
        obstacle.write_text("existing file")
        self.install("--dry-run", code=1)
        self.install(code=1)
        self.assertFalse(self.codex.exists())
        self.assertFalse(self.state.exists())
        obstacle.unlink()
        self.state.parent.mkdir(parents=True)
        self.state.write_text("also a file")
        self.install(code=1)
        self.assertFalse(self.codex.exists())

    def test_bad_library_cannot_partially_install(self):
        (self.repo / "t3-code/second-opinion/SKILL.md").write_text("missing header")
        self.install(code=1)
        self.assertEqual(list(self.home.iterdir()), [])
