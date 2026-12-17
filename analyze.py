"""Rebuild the frozen comparison and the LaTeX evidence appendix, offline."""
import csv, json, hashlib
from collections import Counter
from pathlib import Path

root = Path("runs/2026-12-17T13-41-12-102Z")
out = Path("results")
categories = "Location|Personal info|Financial info|Health and fitness|Messages|Photos and videos|Audio|Files and docs|Calendar|Contacts|App activity|Web browsing|App info and performance|Device or other IDs".split("|")
apps = {3:"WhatsApp",6:"imo",7:"CapCut",12:"ShareKaro",20:"Telegram"}

def read(name):
    return json.loads((root/(name+".json")).read_text(encoding="utf8"))

def build():
    events = [json.loads(s) for s in (root/"events.jsonl").read_text(encoding="utf8").splitlines()]
    hashes = {e["appId"]: e["sha256"] for e in events if "sha256" in e}
    with (out/"decisions.csv").open(encoding="utf8") as f:
        rows = list(csv.DictReader(f))
    ledger = {(r["appId"],r["action"],r["subtype"]):r for r in rows}
    if len(ledger)!=len(rows):
        raise ValueError("Duplicate review key")
    totals, summary, appendix = Counter(), [], []
    for item in read("chart"):
        rank, key = item["rank"], item["appId"]
        if rank not in apps:
            continue
        data, counts = read(key), Counter()
        snap = root/"policies"/(key+".txt")
        if snap.exists() and hashlib.sha256(snap.read_bytes()).hexdigest()!=hashes[key]:
            raise ValueError("Changed policy "+key)
        grouped = {g:[] for g in categories}
        appendix.append(r"\medskip\par{\large\bfseries\color{ocean}"+apps[rank]+r"}\par\smallskip")
        for action,field in [("collect","collectedData"),("share","sharedData")]:
            for x in data[field]:
                r = ledger.pop((key,action,x["data"]))
                code = r["code"]
                if code not in ("C","L","U","D") or not r["basis"] or not r["sentences"]:
                    raise ValueError(r)
                counts[code]+=1
                grouped[x["type"]].append(dict(x,action=action,review=r))
                label = ("Share "+x["data"] if action=="share" else x["data"])
                appendix.append(r"\entry{"+label+"}{"+code+"}{"+r["sentences"]+"}{"+r["basis"]+"}")
        record = dict(item,metadata=read(key+".metadata"),permissions=read(key+".permissions"),
                      policy=data["privacyPolicyUrl"],sha256=hashes[key],security=data["securityPractices"],categories=grouped)
        (out/(key+".json")).write_text(json.dumps(record,indent=2)+"\n",encoding="utf8")
        totals.update(counts)
        summary.append([apps[rank],len(data["collectedData"]),len(data["sharedData"]),*[counts[k] for k in "CLUD"]])
        if rank in (6,7):
            appendix.append(r"\footline\newpage\evidence")
    if ledger or len(summary)!=5:
        raise ValueError("Unmatched reviews or missing apps")
    with (out/"summary.csv").open("w",newline="",encoding="utf8") as f:
        w=csv.writer(f)
        w.writerow("app collected shared C L U D".split())
        w.writerows(summary)
    Path("docs/ledger.tex").write_text("\n".join(appendix)+"\n",encoding="utf8")
    return totals

if __name__=="__main__":
    counts=build()
    print(counts, f"Support {counts['C']/sum(counts.values()):.1%}")
