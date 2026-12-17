"""Show one app's evidence from the frozen run with no network dependency."""
import json
from pathlib import Path
from argparse import ArgumentParser
p=ArgumentParser()
p.add_argument("package",nargs="?",default="com.lemon.lvoverseas")
p.add_argument("--json",action="store_true")
args=p.parse_args()
files={f.stem:f for f in Path("results").glob("*.json")}
if args.package not in files:
    p.error("Choose one of "+", ".join(files))
app=json.loads(files[args.package].read_text(encoding="utf8"))
if args.json:
    print(json.dumps(app,indent=2))
else:
    print(app["title"],app["policy"])
    print("Permission groups",", ".join(app["permissions"]))
    for group,items in app["categories"].items():
        for x in items:
            r=x["review"]
            print(x["action"],group,"/",x["data"],r["code"],"S"+r["sentences"],r["basis"])
