from pathlib import Path
import plistlib
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / "workflows" / "apple-music"


class AppleMusicWorkflowTest(unittest.TestCase):
    def test_single_workflow_exposes_all_commands(self):
        info_path = WORKFLOW / "info.plist"
        self.assertTrue(info_path.is_file(), f"missing {info_path}")
        with info_path.open("rb") as handle:
            workflow = plistlib.load(handle)

        self.assertEqual(workflow["name"], "Apple Music")
        self.assertEqual(len(list((ROOT / "workflows").glob("*/info.plist"))), 1)

        objects = workflow["objects"]
        by_uid = {obj["uid"]: obj for obj in objects}
        connections = workflow["connections"]

        def destinations(uid):
            return [edge["destinationuid"] for edge in connections.get(uid, [])]

        keyword_objects = {
            obj["config"]["keyword"]: obj
            for obj in objects
            if obj["type"] == "alfred.workflow.input.keyword"
        }
        expected_keywords = {
            "mrepeat",
            "mshuffle",
            "mlesssuggest",
            "mmoresuggest",
            "mless-suggest",
            "mmore-suggest",
        }
        self.assertEqual(set(keyword_objects), expected_keywords)

        expected_fragments = {
            "mrepeat": ["song repeat"],
            "mshuffle": ["shuffle enabled"],
            "mlesssuggest": ["favorited", "disliked"],
            "mmoresuggest": ["favorited", "disliked"],
            "mless-suggest": ["favorited", "disliked"],
            "mmore-suggest": ["favorited", "disliked"],
        }

        for keyword, keyword_obj in keyword_objects.items():
            action_uids = [
                uid
                for uid in destinations(keyword_obj["uid"])
                if by_uid[uid]["type"] == "alfred.workflow.action.script"
            ]
            self.assertEqual(len(action_uids), 1, keyword)
            action_uid = action_uids[0]

            external_objects = [
                obj
                for obj in objects
                if obj["type"] == "alfred.workflow.trigger.external"
                and obj["config"]["triggerid"] == keyword
            ]
            self.assertEqual(len(external_objects), 1, keyword)
            self.assertIn(action_uid, destinations(external_objects[0]["uid"]))

            action = by_uid[action_uid]
            match = re.search(r"\./([^\s]+)", action["config"]["script"])
            if match is None:
                self.fail(f"no script reference for {keyword}")
            script_path = WORKFLOW / match.group(1)
            self.assertTrue(script_path.is_file(), str(script_path))
            script = script_path.read_text()
            for fragment in expected_fragments[keyword]:
                self.assertIn(fragment, script, f"{keyword}: {script_path}")


if __name__ == "__main__":
    unittest.main()
