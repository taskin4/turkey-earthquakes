<h1 align="center">turkey-earthquakes</h1>

<p align="center">
  Real-time earthquake data for Turkey: AFAD + Kandilli in one clean JSON API.<br>
  <b>Türkiye deprem verileri</b>: AFAD ve Kandilli tek bir JSON API'de.
</p>

<p align="center">
  <a href="https://son-deprem.com/developers"><img alt="docs" src="https://img.shields.io/badge/docs-son--deprem.com-111?style=flat-square"></a>
  <a href="https://api.son-deprem.com/openapi.json"><img alt="OpenAPI 3.1" src="https://img.shields.io/badge/OpenAPI-3.1-6BA539?style=flat-square"></a>
  <img alt="free" src="https://img.shields.io/badge/price-free-D97757?style=flat-square">
  <img alt="license" src="https://img.shields.io/badge/license-MIT-blue?style=flat-square">
</p>

<p align="center"><a href="#english">English</a> · <a href="#türkçe">Türkçe</a></p>

---

## English

Turkey has two official earthquake catalogs: **AFAD** and **Kandilli Observatory**. They report the same events at different times, with different magnitudes and different location names.

[SON-DEPREM](https://son-deprem.com) merges them into one deduplicated event stream, refreshed every minute, and serves it over a small REST API.

```bash
curl -s "https://api.son-deprem.com/v1/earthquakes/latest" \
  -H "Authorization: Bearer $SD_API_KEY"
```

### Get a key

1. Create a free account at [son-deprem.com](https://son-deprem.com/kayit-ol).
2. Go to **Settings → API keys** and create a key (`sd_live_…`).
3. `export SD_API_KEY=sd_live_...`

Free keys allow **60 requests/min** and **5,000 requests/day**. Call the API from your backend; browser CORS is disabled for other origins.

### Endpoints

| Endpoint | What you get |
| --- | --- |
| `GET /v1/earthquakes/latest` | Most recent earthquakes |
| `GET /v1/earthquakes` | Archive search: `start`, `end`, `minMagnitude`, `maxMagnitude`, `province`, `district`, `bbox`, `limit`, `cursor` |
| `GET /v1/earthquakes/{id}` | One event with every AFAD / Kandilli measurement |
| `GET /v1/stats` | Last 24 h: count, max magnitude, average depth |
| `GET /v1/sources` | Health and freshness of each source |

Full schema: [`openapi.json`](./openapi.json) (live: https://api.son-deprem.com/openapi.json)

### An event

```json
{
  "id": "2f5c1d0e-9a7b-4c1e-8d2f-0b1a2c3d4e5f",
  "originTime": "2026-12-08T10:42:17+00:00",
  "location": "Sındırgı (Balıkesir)",
  "province": "Balıkesir",
  "district": "Sındırgı",
  "coordinates": { "latitude": 39.21, "longitude": 28.17 },
  "depthKm": 7.4,
  "magnitude": 3.8,
  "magnitudeType": "ML",
  "preferredSource": "afad",
  "revision": 2,
  "updatedAt": "2026-12-08T10:44:02+00:00",
  "freshness": "fresh"
}
```

- Times are UTC.
- `magnitude` is the preferred value: Mw over ML over MD over M.
- `freshness: "stale"` means the upstream sources are delayed. It does not mean nothing happened.

### Examples

| | |
| --- | --- |
| [`examples/shell/latest.sh`](examples/shell/latest.sh) | latest events with `curl` + `jq` |
| [`examples/node/latest.mjs`](examples/node/latest.mjs) | Node 18+, zero dependencies |
| [`examples/node/watch.mjs`](examples/node/watch.mjs) | poll every minute, print only new events |
| [`examples/python/latest.py`](examples/python/latest.py) | standard library only |
| [`examples/python/export_csv.py`](examples/python/export_csv.py) | export a date range to CSV (handles pagination and rate limits) |

### No backend? Use the widget

One iframe, no key, no JavaScript, no cookies. See [`widget/`](widget/) or the generator at https://son-deprem.com/deprem-widget

### Errors

```json
{ "error": { "code": "RATE_LIMITED", "message": "Rate limit exceeded…", "requestId": "…" } }
```

- `code` is stable: `API_KEY_REQUIRED`, `API_KEY_INVALID`, `SCOPE_REQUIRED`, `ORIGIN_FORBIDDEN`, `INVALID_PARAMETERS` (with `field`), `NOT_FOUND`, `RATE_LIMITED`, `INTERNAL_ERROR`.
- Messages are in English. Send `Accept-Language: tr` for Turkish.

### Credit & disclaimer

The data comes from [AFAD](https://deprem.afad.gov.tr) and [Kandilli Observatory (KOERI)](http://www.koeri.boun.edu.tr). Please credit them and **SON-DEPREM (son-deprem.com)**.

This is **not** an early-warning system. In an emergency, follow official AFAD announcements.

---

## Türkçe

Türkiye'nin iki resmî deprem kataloğu var: **AFAD** ve **Kandilli Rasathanesi**. Aynı depremi farklı zamanlarda, farklı büyüklük ve yer adlarıyla yayımlıyorlar.

[SON-DEPREM](https://son-deprem.com) ikisini tekrarsız tek bir listede birleştirir, dakikada bir günceller ve küçük bir REST API ile sunar.

### Başlangıç

1. [son-deprem.com](https://son-deprem.com/kayit-ol)'da ücretsiz hesap aç.
2. **Ayarlar → API anahtarları** bölümünden anahtar oluştur (`sd_live_…`).
3. İsteklere `Authorization: Bearer <anahtar>` başlığını ekle.

```bash
curl -s "https://api.son-deprem.com/v1/earthquakes?province=izmir&minMagnitude=3" \
  -H "Authorization: Bearer $SD_API_KEY" -H "Accept-Language: tr"
```

- **Kota:** Ücretsiz anahtarla dakikada 60, günde 5.000 istek.
- **Sunucudan çağır:** Anahtarını tarayıcı koduna koyma; API'yi kendi sunucundan çağır.
- **Dil:** `Accept-Language: tr` gönderirsen hata mesajları Türkçe döner.

**Uç noktalar:** Yukarıdaki tabloya bak. Ayrıntılı Türkçe doküman: https://son-deprem.com/api-dokumantasyonu

**Kod yazmadan:** Sitene tek satırla son depremler kutusu ekle: https://son-deprem.com/deprem-widget

**Aylık istatistikler:** https://son-deprem.com/deprem-raporu

**Kaynak ve uyarı:** Veriler AFAD ve Kandilli Rasathanesi'ne aittir. Kullanırken onları ve **SON-DEPREM (son-deprem.com)**'u kaynak göster.

Bu bir erken uyarı sistemi **değildir**. Acil durumlarda AFAD'ın resmî duyurularını takip et.

---

<sub>Code in this repository is MIT licensed. The earthquake data belongs to its original agencies.</sub>
