#!/usr/bin/env bash
# Latest earthquakes in Turkey as a compact table.
# usage: SD_API_KEY=sd_live_... ./latest.sh [minMagnitude]
set -euo pipefail
: "${SD_API_KEY:?set SD_API_KEY}"
min="${1:-0}"

curl -fsS "https://api.son-deprem.com/v1/earthquakes?minMagnitude=${min}&limit=20" \
  -H "Authorization: Bearer ${SD_API_KEY}" |
  jq -r '.data[] | [.originTime[0:16], (.magnitude|tostring) + " " + .magnitudeType, (.depthKm // "-" | tostring) + " km", .location] | @tsv' |
  column -t -s $'\t'
