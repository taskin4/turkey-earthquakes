# Widget

Paste this into any HTML page:

```html
<iframe src="https://son-deprem.com/embed/son-depremler" title="Türkiye son depremler" width="100%" height="640" loading="lazy" referrerpolicy="no-referrer" sandbox="allow-scripts allow-popups allow-popups-to-escape-sandbox"></iframe>
<p><small>Deprem verileri: <a href="https://son-deprem.com/">SON-DEPREM</a></small></p>
```

- To show one province only, add `?il=<province>` to the iframe URL, e.g. `?il=izmir`. Then point the credit link at `https://son-deprem.com/son-depremler/izmir`.
- It shows the last 10 events from the past 7 days and refreshes every minute.
- It has no JavaScript inside the frame, sets no cookies and does no tracking.
- To pick a province from a list, use the generator: https://son-deprem.com/deprem-widget
- For a working page, see [`example.html`](example.html).
