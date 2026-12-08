"""Export earthquakes for a date range to CSV, following pagination.

usage:
  SD_API_KEY=sd_live_... python export_csv.py 2026-11-01 2026-12-01 > november.csv
  SD_API_KEY=sd_live_... python export_csv.py 2026-11-01 2026-12-01 --min 3 --province izmir > izmir.csv
"""
import argparse
import csv
import json
import os
import sys
import time
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

API = "https://api.son-deprem.com/v1/earthquakes"
FIELDS = ["id", "originTime", "magnitude", "magnitudeType", "depthKm", "latitude", "longitude",
          "location", "province", "district", "preferredSource", "revision"]


def get(params):
    req = Request(f"{API}?{urlencode(params)}", headers={"Authorization": f"Bearer {os.environ['SD_API_KEY']}"})
    for attempt in range(5):
        try:
            with urlopen(req, timeout=20) as res:
                return json.load(res)
        except HTTPError as err:
            if err.code == 429:  # free keys: 60/min
                time.sleep(2 ** attempt * 5)
                continue
            raise
    raise RuntimeError("rate limited too many times")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("start", help="YYYY-MM-DD (Istanbul time)")
    p.add_argument("end", help="YYYY-MM-DD, exclusive")
    p.add_argument("--min", type=float, dest="min_magnitude")
    p.add_argument("--province")
    a = p.parse_args()

    params = {"start": f"{a.start}T00:00:00+03:00", "end": f"{a.end}T00:00:00+03:00", "limit": 100}
    if a.min_magnitude is not None:
        params["minMagnitude"] = a.min_magnitude
    if a.province:
        params["province"] = a.province

    out = csv.DictWriter(sys.stdout, fieldnames=FIELDS)
    out.writeheader()
    total = 0
    while True:
        page = get(params)
        for q in page["data"]:
            out.writerow({**{k: q.get(k) for k in FIELDS}, **q["coordinates"]})
        total += len(page["data"])
        cursor = page["meta"].get("nextCursor")
        if not cursor:
            break
        params["cursor"] = cursor
        time.sleep(1.1)
    print(f"{total} earthquakes", file=sys.stderr)


if __name__ == "__main__":
    main()
