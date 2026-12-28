from contextlib import redirect_stdout
from io import StringIO
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import workflow as w


class Workflow(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.fields = dict.fromkeys(w.FIELDS, "known")
        self.fields.update(project="Example", next="Run the local fixture")
        quiet = redirect_stdout(StringIO())
        quiet.__enter__()
        self.addCleanup(quiet.__exit__, None, None, None)

    def test_start_and_resume(self):
        (self.root / ".git").mkdir()
        w.create(self.root, "init", self.fields)
        w.check(self.root)
        current = self.root / "CURRENT.md"
        self.assertIn(self.fields["next"], current.read_text())
        current.write_text("[missing](no-such-file.md)")
        with self.assertRaises(SystemExit):
            w.check(self.root)

    def test_migrate_twice(self):
        old = self.root / "AGENTS.md"
        old.write_text("Keep the release rules")
        with self.assertRaises(SystemExit):
            w.create(self.root, "init", self.fields)
        w.plan(self.root)
        self.assertEqual(list(self.root.iterdir()), [old])
        w.create(self.root, "adopt", self.fields)
        w.create(self.root, "adopt", dict(self.fields, next="wrong"))
        self.assertEqual(old.read_text(), "Keep the release rules")
        self.assertNotIn("wrong", (self.root / "CURRENT.md").read_text())

    def test_linked_tree(self):
        (self.root / "knowledge").symlink_to(self.root.parent)
        with self.assertRaises(SystemExit):
            w.create(self.root, "adopt", self.fields)
        self.assertFalse((self.root / "CURRENT.md").exists())

    def test_install(self):
        with patch.dict(os.environ, HOME=str(self.root)):
            conflict = self.root / ".claude/skills/migrate-project"
            conflict.mkdir(parents=True)
            with self.assertRaises(SystemExit):
                w.install()
            self.assertFalse((self.root / ".agents").exists())
            conflict.rmdir()
            w.install()
            w.install()
            self.assertTrue((conflict / "SKILL.md").is_file())
