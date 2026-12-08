"""Latest earthquakes in Turkey. Python 3.8+, standard library only.

usage: SD_API_KEY=sd_live_... python latest.py
"""
import json
import os
from urllib.request import Request, urlopen

req = Request(
    "https://api.son-deprem.com/v1/earthquakes/latest",
    headers={"Authorization": f"Bearer {os.environ['SD_API_KEY']}"},
)
with urlopen(req, timeout=10) as res:
    for q in json.load(res)["data"]:
        depth = "-" if q["depthKm"] is None else f"{q['depthKm']} km"
        print(f"{q['originTime'][:16]}  {q['magnitude']:.1f} {q['magnitudeType']:<3} {depth:>8}  {q['location']}")
