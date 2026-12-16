# Beauty Kalman rankings

A single-page web app that ranks makeup products within each category using a Kalman filter.
It blends each product's star rating, review count, share of free-sample (syndicated) reviews,
recommend rate and your own votes into one quality estimate with an uncertainty range.

- `index.html` – the whole app (no build step)
- `data.json` – product data, prepared from a spreadsheet by `scripts/`
- `features.js` – turns review tags (pros, cons, best uses) into skin-fit scores and traits; used by the app and by `scripts/add_features.js`
- `scripts/ods.py` converts the `.ods` sheet to CSV, `scripts/prep.py` cleans and dedupes it, `scripts/add_features.js` adds profile features and writes `data.json`

Open the **About** page in the app for a plain-language explanation of the ranking.

Run locally: `python3 -m http.server` in this folder, then open http://localhost:8000.
