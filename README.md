# mgsynergy.co.uk

Static Astro site. Brand tokens live in `src/styles/global.css`; homepage content in `src/pages/index.astro`; legal pages are the Markdown files in `src/pages/`.

## Run locally
```
npm install
npm run dev        # http://localhost:4321
```

## Deploy (Cloudflare Pages)
1. Push this folder to a GitHub repo (e.g. `mgsynergy-site`).
2. Cloudflare dashboard → Workers & Pages → Create → Pages → Connect to Git → pick the repo.
3. Framework preset: **Astro**. Build command `npm run build`, output `dist`.
4. Environment variables (Production):
   - `PUBLIC_FORM_WEBHOOK` = n8n production webhook URL
   - `PUBLIC_CF_ANALYTICS_TOKEN` = Web Analytics token (Cloudflare → Analytics → Web Analytics → add site)
5. Custom domain + DNS: Jack's go-live task. **Do not touch the MX records at IONOS.**

## To-dos before launch
- Max: add `public/demo.mp4` + `public/demo-poster.jpg`, set `HAS_DEMO_VIDEO = true` in `index.astro`.
- Zara: add social links in `src/layouts/Base.astro` footer.
- n8n: webhook must accept POST JSON and allow CORS from https://www.mgsynergy.co.uk (fields: name, business, phone, email, interest, message, consent, source, submitted_at).
