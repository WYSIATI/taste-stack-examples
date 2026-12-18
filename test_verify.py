import unittest
from verify import read, check

class Nightshift(unittest.TestCase):
    def setUp(self):
        self.camera, self.motion = read("camera-input.json"), read("motion.json")
    def test_true_counts(self):
        self.assertEqual(check(self.camera,self.motion)["recent_failures"],3)
    def test_shift_as_recent(self):
        with self.assertRaisesRegex(ValueError,"Recent failures"):
            check(self.camera,self.motion,recent_failures=32)
    def test_wrong_cause_same_count(self):
        self.camera["sizes"][0]["states"][2]["rows"][1]["why"]="Timeout"
        with self.assertRaisesRegex(ValueError,"Filter changed"):
            check(self.camera,self.motion)
    def test_cursor_on_the_wrong_button(self):
        self.motion["clicks"][1]["cursor"][0]-=120
        with self.assertRaisesRegex(ValueError,"Pointer missed"):
            check(self.camera,self.motion)
    def test_crop_cuts_off_first_column(self):
        self.motion["results"][2]["table"][0]=-30
        with self.assertRaisesRegex(ValueError,"table clipped"):
            check(self.camera,self.motion)
