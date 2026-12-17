"""Screen sentences for review. A hit never establishes agreement by itself."""
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path
import spacy

nlp = spacy.blank("en")
nlp.add_pipe("sentencizer")
patterns = {
    "Name": r"names?", "User IDs": r"user (?:ids?|identifiers?)|unique identifier",
    "Installed apps": r"installed (?:applications|apps)", "Diagnostics":r"diagnostics?",
    "App interactions":r"interactions?|usage", "In-app search history":r"search(?:es| history)",
    "Files and docs":r"files?|documents?", "Other in-app messages":r"messages?",
    "Voice or sound recordings":r"voice messages?|audio recordings?", "Music files":r"music",
    "Other audio files":r"audio", "User payment info":r"payment (?:information|methods?)",
    "Other user-generated content":r"user content|status updates?|templates?",
    "Other app performance data":r"performance", "Other actions":r"actions?",
    "Phone number": r"(?:phone|mobile|telephone) numbers?",
    "Email address": r"e-?mail addresses|e-?mail address|e-?mail",
    "Contacts": r"contacts|address book",
    "Device or other IDs": r"(?:device|advertising) (?:ids?|identifiers?)|imei",
    "Crash logs": r"crash (?:logs?|reports?|data)",
    "Approximate location": r"(?:approximate|coarse|general) location",
    "Precise location": r"(?:precise|exact|gps) location",
    "Photos": r"photos?|photographs?",
    "Videos": r"videos?",
    "Purchase history": r"purchase history|transaction history",
}
verbs = {"collect":r"collect(?:s|ed|ing|ion)?|obtain(?:s|ed|ing)?|receive[sd]?|provid(?:e[sd]?|ing)",
         "share":r"shar(?:e[sd]?|ing)|disclos(?:e[sd]?|ing|ure)|transfer(?:s|red)?"}


def label_rows(data, action):
    key, fallback = ("collectedData","dataCollected") if action=="collect" else ("sharedData","dataShared")
    rows = data.get(key, data.get(fallback))
    if not isinstance(rows,list):
        raise ValueError("Missing label field "+key)
    return rows


def screen(data, text):
    if not text.strip():
        raise ValueError("Missing policy")
    sentences = [s.text.strip() for s in nlp(text).sents]
    for action, expression in verbs.items():
        labels = {r["data"]:r for r in label_rows(data,action)}
        for name, pattern in patterns.items():
            hits = []
            for i, s in enumerate(sentences,1):
                if re.search(r"\b(?:"+pattern+r")\b",s,re.I) and re.search(r"\b(?:"+expression+r")\b",s,re.I):
                    flag = "context" if re.search(r"\b(no|never|not|may|might|if|unless|only|without)\b|n't",s,re.I) else "candidate"
                    hits.append((i,flag,s))
            if name in labels or hits:
                for i,flag,s in hits or [("", "no rule hit","")]:
                    yield [action,name,name in labels,labels.get(name,{}).get("purpose",""),i,flag,s]


def score(decisions):
    counts = Counter(decisions)
    if set(counts)-set("CDLPU"):
        raise ValueError("Review decisions must be C, D, L, P or U")
    n = sum(counts.values())-counts["U"]
    return dict(n=n,unresolved=counts["U"],alignment=counts["C"]/n if n else None,
                contradiction=counts["D"]/n if n else None)


def run(root):
    target = root/"review.csv"
    with target.open("x",newline="",encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow("app action subtype listed purposes sentence flag evidence reviewer1 reviewer2 final rationale".split())
        for app in json.loads((root/"chart.json").read_text(encoding="utf8")):
            key = app["appId"]
            policy = root/"policies"/(key+".txt")
            if not policy.exists():
                continue
            data = json.loads((root/(key+".json")).read_text(encoding="utf8"))
            rows = list(screen(data,policy.read_text(encoding="utf8")))
            for row in rows:
                writer.writerow([key]+["'"+v if isinstance(v,str) and v.startswith(("=","+","-","@")) else v for v in row]+[""]*4)
            print(key,len(rows),"evidence rows")


if __name__=="__main__":
    run(Path(sys.argv[1]))
