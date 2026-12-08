// Poll once a minute and print only new earthquakes (optionally above a magnitude).
// usage: SD_API_KEY=sd_live_... node watch.mjs 3.5
const key = process.env.SD_API_KEY;
if (!key) throw new Error("set SD_API_KEY");
const min = Number(process.argv[2] ?? 0);
const seen = new Set();
let first = true;

async function tick() {
  try {
    const res = await fetch(`https://api.son-deprem.com/v1/earthquakes?minMagnitude=${min}&limit=50`, {
      headers: { Authorization: `Bearer ${key}` },
      signal: AbortSignal.timeout(10_000),
    });
    if (!res.ok) return console.error(`HTTP ${res.status}`);
    const { data } = await res.json();
    for (const q of data.reverse()) {
      const id = `${q.id}:${q.revision}`;
      if (seen.has(id)) continue;
      seen.add(id);
      if (!first) console.log(`${q.originTime}  M${q.magnitude.toFixed(1)}  ${q.location}  (${q.depthKm ?? "?"} km, ${q.preferredSource})`);
    }
    first = false;
  } catch (err) {
    console.error(err.message);
  }
}

await tick();
console.log(`watching for M${min}+ … (Ctrl+C to stop)`);
setInterval(tick, 60_000);
