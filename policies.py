"""Extract the policy linked by Play. Retain failures and local snapshots."""
import datetime as dt
import hashlib
import json
import sys
from urllib.request import urlopen
from pathlib import Path
import trafilatura as tr

root = Path(sys.argv[1])
out = root / "policies"
out.mkdir(exist_ok=True)
for app in json.loads((root/"chart.json").read_text(encoding="utf8")):
    key = app["appId"]
    event = {"appId": key, "event": "policy"}
    try:
        url = json.loads((root/f"{key}.json").read_text(encoding="utf8"))["privacyPolicyUrl"]
        event["url"] = url
        if not url.startswith("https://"):
            raise ValueError("Expected HTTPS")
        target = out / (key+".txt")
        if target.exists():
            raise FileExistsError("Preserved previous text")
        with urlopen(url, timeout=18) as response:
            html = response.read()
            event["resolved"] = response.url.split("?")[0]
        if not html:
            raise ValueError("No HTML")
        text = tr.extract(html, include_comments=False, include_tables=True)
        if not text or len(text)<500:
            raise ValueError("Missing or short extraction")
        data = text.encode()
        target.write_bytes(data)
        event.update(chars=len(text),sha256=hashlib.sha256(data).hexdigest())
    except Exception as error:
        event["error"] = str(error)[:160]
    event["utc"] = dt.datetime.now(dt.timezone.utc).isoformat()
    with (root/"events.jsonl").open("a", encoding="utf8") as f:
        print(json.dumps(event),file=f)
    print(key,event.get("chars",event.get("error")),flush=True)
