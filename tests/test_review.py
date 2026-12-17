import unittest
from review import screen, score, label_rows

class Review(unittest.TestCase):
    label = dict(collectedData=[{"data":"Contacts"}],sharedData=[])

    def test_schema(self):
        self.assertEqual(label_rows({"dataShared":[]}, "share"),[])
        with self.assertRaises(ValueError):
            label_rows({}, "collect")

    def test_context(self):
        for word in ["never","may"]:
            self.assertEqual(list(screen(self.label,f"We {word} collect contacts."))[0][5],"context")

    def test_actions(self):
        rows=list(screen(self.label,"We share contacts."))
        self.assertEqual(rows[0][5],"no rule hit")
        self.assertEqual(rows[1][:3],["share","Contacts",False])

    def test_missing(self):
        with self.assertRaises(ValueError):
            list(screen(self.label,""))

    def test_denominator(self):
        self.assertEqual(score("CDLPU")["alignment"],.25)
        self.assertIsNone(score("UU")["alignment"])
        with self.assertRaises(ValueError):
            score("CX")
