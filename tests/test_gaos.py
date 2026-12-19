import copy
import json
import pathlib
import shutil
import tempfile
import unittest
import gaos

class CommunityChecks(unittest.TestCase):
    def setUp(self):
        self.profile=gaos.read_json(gaos.ROOT/"config/profile.example.json")
    def test_templates_valid(self):
        self.assertEqual([],gaos.validate_profile(self.profile))
        self.assertEqual([],gaos.validate_profile(gaos.read_json(gaos.ROOT/"examples/demo-profile.json")))
    def test_geography_and_targets_are_editable(self):
        p=copy.deepcopy(self.profile)
        p["markets"]["priority_geographies"]=["Japan","Brazil","Global"]
        p["targets"]["monthly_revenue"]=150000
        p["currency"]="JPY"
        self.assertEqual([],gaos.validate_profile(p))
    def test_empty_and_optional_preferences(self):
        self.assertIsNone(self.profile["commercial"]["minimum_project_value"])
        self.assertEqual([],gaos.validate_profile(self.profile))
    def test_reject_bad_commercial_values(self):
        self.profile["commercial"]["minimum_project_value"]=-1
        self.profile["commercial"]["preferred_project_value_min"]=10
        self.profile["commercial"]["preferred_project_value_max"]=5
        self.assertGreaterEqual(len(gaos.validate_profile(self.profile)),2)
    def test_invalid_weights(self):
        self.profile["lead_scoring"]["weights"]["service_fit"]=99
        self.assertTrue(gaos.validate_profile(self.profile))
    def test_invalid_exclusion(self):
        self.profile["markets"]["priority_geographies"]=["Japan"]
        self.profile["markets"]["excluded_geographies"]=["japan"]
        self.assertTrue(gaos.validate_profile(self.profile))
    def test_skill_inventory(self):
        self.assertEqual(18,len(gaos.inventory()))
    def test_private_profile_no_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            path=pathlib.Path(d)/".gaos/profile.json"
            gaos.save_json(path,self.profile)
            with self.assertRaises(FileExistsError):gaos.save_json(path,{"bad":"overwrite"})
            self.assertEqual(self.profile,gaos.read_json(path))
    def test_install_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            root=pathlib.Path(d)
            shutil.copytree(gaos.ROOT/gaos.CANONICAL,root/gaos.CANONICAL)
            self.assertEqual(36,gaos.install_agent("all",root))
            self.assertEqual(0,gaos.install_agent("all",root))
            for target in (".claude/skills",".cursor/skills"):
                self.assertEqual(18,len(list((root/target).glob("*/SKILL.md"))))
            custom=next((root/".claude/skills").glob("*/SKILL.md"))
            custom.write_text("custom",encoding="utf-8")
            with self.assertRaises(FileExistsError):gaos.install_agent("all",root)
            self.assertEqual("custom",custom.read_text(encoding="utf-8"))

if __name__=="__main__": unittest.main()
