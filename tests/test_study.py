import unittest
import json
import analyze

class Study(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(analyze.build(), {"C":39,"L":8,"U":7})

    def test_grouping(self):
        rows = [json.loads(f.read_text(encoding="utf8")) for f in analyze.out.glob("*.json")]
        self.assertEqual(sorted(r["rank"] for r in rows),list(analyze.apps))
        for r in rows:
            self.assertEqual(len(r["categories"]),14)
            label=analyze.read(r["appId"])
            for act,key in (("collect","collectedData"),("share","sharedData")):
                items=[x for group in r["categories"].values() for x in group if x["action"]==act]
                self.assertCountEqual([x["data"] for x in items],[x["data"] for x in label[key]])
                self.assertTrue(all(x["review"]["subtype"]==x["data"] for x in items))
