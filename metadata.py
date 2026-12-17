"""Record Play metadata and permission groups separately from disclosures."""
import json,sys
from datetime import datetime,timezone
from pathlib import Path
import google_play_scraper as g
root=Path(sys.argv[1])
for entry in json.loads((root/'chart.json').read_text(encoding='utf8')):
    if entry['rank'] not in [3,6,7,12,20]:
        continue
    key=entry['appId']
    for kind,call in [('metadata',g.app),('permissions',g.permissions)]:
        event=dict(utc=datetime.now(timezone.utc).isoformat(),appId=key,event=kind)
        try:
            data=call(key,lang='en',country='bd',timeout=18)
            if kind=='metadata':
                data={k:data.get(k) for k in ['title','genre','installs','developer','containsAds','adSupported','privacyPolicy','version']}
            with (root/(key+'.'+kind+'.json')).open('x',encoding='utf8') as f:
                json.dump(data,f,indent=2)
            event['fields']=len(data)
        except Exception as exc:
            event['error']=str(exc)[:100]
        with (root/'events.jsonl').open('a',encoding='utf8') as f:
            print(json.dumps(event),file=f)
        print(event,flush=True)
