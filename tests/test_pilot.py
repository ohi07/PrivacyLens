import csv
import json
import unittest
from pathlib import Path
from collections import Counter

class Pilot(unittest.TestCase):
    def test_snapshot(self):
        folder = Path("runs/2026-12-17T13-23-30-855Z")
        chart = json.loads((folder/"chart.json").read_text(encoding="utf8"))
        self.assertEqual(len(chart), 10)
        with open("pilot.csv",encoding="utf8") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(Counter(r["code"] for r in rows), {"C":9,"U":2,"X":1})
        self.assertEqual(len({(r["rank"],r["subtype"]) for r in rows}),12)
        for row in rows:
            key = chart[int(row["rank"])-1]["appId"]
            label = json.loads((folder/(key+".json")).read_text(encoding="utf8"))
            self.assertEqual(row["label_collected"]=="yes",
                             row["subtype"] in {x["data"] for x in label["collectedData"]})
