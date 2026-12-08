// Latest earthquakes in Turkey. Node 18+, no dependencies.
// usage: SD_API_KEY=sd_live_... node latest.mjs
const key = process.env.SD_API_KEY;
if (!key) throw new Error("set SD_API_KEY");

const res = await fetch("https://api.son-deprem.com/v1/earthquakes/latest", {
  headers: { Authorization: `Bearer ${key}` },
  signal: AbortSignal.timeout(10_000),
});
if (!res.ok) {
  const { error } = await res.json().catch(() => ({}));
  throw new Error(`${res.status} ${error?.code ?? ""} ${error?.message ?? ""}`);
}

const { data } = await res.json();
console.table(data.map((q) => ({
  time: new Date(q.originTime).toLocaleString("tr-TR", { timeZone: "Europe/Istanbul" }),
  mag: `${q.magnitude.toFixed(1)} ${q.magnitudeType}`,
  depth: q.depthKm == null ? "-" : `${q.depthKm} km`,
  where: q.location,
})));
