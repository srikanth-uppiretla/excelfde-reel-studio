import json, tempfile, shutil, unittest
from pathlib import Path
from engine.project import compile_project, ROOT, destination, read, put, slug, fr


class Studio(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.p = Path(tmp.name) / "episodes" / "08"
        shutil.copytree(ROOT / "templates/starter", self.p)
        self.edit = self.p / "reel.json"
        self.d = json.loads(read(self.edit))

    def test_corrected_closing(self):
        data, srt = compile_project(ROOT / "examples/05")
        self.assertIn("Explore ExcelFDE.", srt)
        self.assertNotIn("Academy", srt)
        self.assertEqual(data["brand"], "ExcelFDE")
        self.assertEqual(fr(data["seconds"]), 2370)

    def test_source_hash(self):
        previous = destination(self.p)
        put(self.p / "Script.txt", "Wrong caption")
        self.assertNotEqual(destination(self.p), previous)
        with self.assertRaises(ValueError):
            compile_project(self.p)

    def test_overlapping_cues(self):
        self.d["captions"][0].append(2.5)
        put(self.edit, self.d)
        with self.assertRaises(ValueError):
            compile_project(self.p)

    def test_unrecognized_drawing(self):
        self.d["scenes"][1][2] = "unknown"
        put(self.edit, self.d)
        with self.assertRaises(ValueError):
            compile_project(self.p)

    def test_unapproved_end_card(self):
        self.d["brand"] = "FDE Academy"
        put(self.edit, self.d)
        with self.assertRaises(ValueError):
            compile_project(self.p)

    def test_working_starter(self):
        d, s = compile_project(self.p)
        self.assertEqual(d["number"], 8)
        self.assertEqual(len(d["cues"]), 9)
        self.assertIn("A17", s)
        for key in ["..", "../05", "08/sub", "x:bad"]:
            with self.assertRaises(ValueError):
                slug(key)
