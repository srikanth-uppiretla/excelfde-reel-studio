import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from engine import script
from engine.project import ROOT, compile_project, read, put


class ScriptWorkflow(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.episode = self.root / "episodes" / "09"
        self.workshop = ROOT / "templates" / "workshop"

    def test_import_preserves_text_and_never_replaces(self):
        original = self.root / "my script.txt"
        original.write_bytes("Is it late?\r\n\r\nLet’s check the real time!".encode())
        with patch.object(script, "ROOT", self.root):
            script.start("09", original)
            with self.assertRaises(ValueError):
                script.start("09", original)
        self.assertEqual(original.read_bytes(), (self.episode / "Original.txt").read_bytes())
        draft = json.loads(read(self.episode / "plan.json"))
        spoken = " ".join(b["say"].replace("|", " ") for b in draft["beats"])
        self.assertEqual(spoken.split(), read(original).split())
        with self.assertRaises(ValueError):
            script.arrange(self.episode)
        self.assertFalse((self.episode / "reel.json").exists())

    def test_new_story(self):
        shutil.copytree(self.workshop, self.episode)
        script.arrange(self.episode)
        d, s = compile_project(self.episode)
        self.assertEqual(len(d["scenes"]), 8)
        self.assertEqual(len(d["cues"]), 13)
        self.assertIn("1970", s)
        self.assertIn("1,000", str(d["scenes"]))
        self.assertEqual(d["brand"], "ExcelFDE")
        self.assertIn("Explore ExcelFDE.", read(self.episode / "Storyboard.md"))

    def test_exact_script_can_end_without_spoken_brand(self):
        shutil.copytree(self.workshop, self.episode)
        plan = json.loads(read(self.episode / "plan.json"))
        for wording in ("Try again.", "FDE Academy."):
            plan["beats"][-1]["say"] = wording
            put(self.episode / "plan.json", plan)
            put(
                self.episode / "Script.txt",
                read(self.workshop / "Script.txt").replace("Explore ExcelFDE.", wording),
            )
            if wording == "Try again.":
                script.arrange(self.episode)
                self.assertEqual(compile_project(self.episode)[0]["brand"], "ExcelFDE")
            else:
                with self.assertRaises(ValueError):
                    script.arrange(self.episode)
        self.assertNotIn("Academy", read(self.episode / "reel.json"))

    def test_workshop_timestamp(self):
        result = subprocess.check_output(
            ["node", "-p", "[1,1000].map(m=>new Date(1798761600*m).toISOString()).join(' ')"],
            text=True,
        )
        self.assertEqual(result.strip(), "1970-01-21T19:39:21.600Z 2027-01-01T00:00:00.000Z")
