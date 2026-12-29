import os
import shutil
import tempfile
import unittest
from pathlib import Path
from frame_tool import call

class ToolTest(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        old = Path.cwd()
        self.addCleanup(os.chdir,old)
        shutil.copyfile(Path(__file__).with_name("check.py"), Path(work.name)/"check.py")
        os.chdir(work.name)

    def test_fraction(self):
        self.assertEqual(call("frames / fps"), ("3 checks passed",False))

    def test_floor_loses_half_second(self):
        self.assertEqual(call("frames // fps"), ("Check failed",True))

    def test_no_overwrite(self):
        Path("frames.py").write_text("keep")
        self.assertTrue(call("frames / fps")[1])
        self.assertEqual(Path("frames.py").read_text(),"keep")

    def test_unknown_expression(self):
        self.assertTrue(call("frames * fps")[1])
        self.assertFalse(Path("frames.py").exists())

if __name__ == "__main__":
    unittest.main()
