# Review notes on the Gemini research file (28 Nov 2026)

## Checked
- The six worked examples in section 17.2 recompute correctly. Differences are rounding only (0.1 to 0.2 kg per acre). The calculator reproduces all six (`node tests/calc.test.js`).
- Section 8a doses match the figures I used in the calculator presets. Where a source gives no dose for an age (BSKKV year 4, hybrid presets for young palms), the calculator says so instead of guessing.

## Gaps in the file
1. **Section 14 (Harvest, tender coconut, copra, post-harvest) is empty.** It needs a second Gemini pass. The Harvest page stays a draft until then.
2. **Section 15 (economics)** gives only two benchmark examples and says the itemised per-acre cost is "Not verified". The profit calculator should wait.
3. **Sources have no links** in the appendix, only names. Each page should link its source documents before publication.
4. Items Gemini itself marks "Not verified" (Goa statistics, water-quality limits, per-nut nutrient removal, a full leaf-nutrient table) stay off the site. The pages say so.

## Decisions for the technical reviewer before any page goes live
1. **Borax dose.** The file gives 50 to 500 g per palm depending on source and severity. It also gives two TNAU numbers (200 g a year in the conflicts log, 250 g in the button-shedding row and FAQ 18). One range, with the condition for each, must be chosen and shown with its source.
2. **Phosphorus at 10 to 20 ppm.** The file halves the phosphate dose here, citing CPCRI. The summary says only that CPCRI skips phosphate above 20 ppm. The calculator uses the halving rule and the page flags it. Please confirm against the CPCRI document.
3. **TNAU "+ 20 kg" and "+ 30 kg" in years 2 and 3** are not labelled in the file. I read them as farmyard manure, consistent with the 10-20-30-40-50 kg manure schedule. Please confirm.
4. **Pesticide registration statements** (section 11 and 12: "registered", "not registered", "banned", "cancelled") depend on the CIB&RC lists dated 2026. Every statement must be checked against the current CIB&RC list before a pests page goes live. Pest and disease pages stay draft until then.
5. **CDB subsidy amounts** (section 1) change by scheme and year. Each must be re-checked on the CDB site and dated before the schemes page goes live.

## Where the file and my site map differ
Gemini's appendix (b) merges pages: it puts diseases and pests on `/coconut-diseases-and-pests/`, spacing with irrigation on one page, and intercropping with economics on one page, and it has no harvest page. I kept the site map from the brief (separate hubs, with one page per pest or disease that has measurable search demand). Tell me if you prefer Gemini's merged version.

## Calculator page status
`/coconut-fertilizer-schedule-and-calculator/` is the first real page. It stays `noindex` and out of the sitemap until the reviewer has signed it off.
