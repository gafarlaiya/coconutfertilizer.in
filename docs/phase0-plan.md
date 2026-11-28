# coconutfertilizer.in: Phase 0 Plan (28 Nov 2026)

Status: the English skeleton is built locally (22 pages, design system, mobile bottom navigation, 11 media placeholders). Nothing is pushed or live. Every page except the home page is a draft with `noindex`, and the sitemap is empty until pages are reviewed.

## 1. How I read the brief
- A full coconut farming platform, built in phases, with fertilizer as one part of it.
- Phase 1 is the knowledge platform, Phase 2 the calculators, Phase 3 the farmer accounts and records, Phase 4 market and directories, Phase 5 the AI assistant.
- No agronomy fact, dose, price, subsidy or pesticide statement goes on a page until it is traceable to a primary source and a named reviewer has signed it off.

## 2. Site map and one URL per search intent

| Nav | URL | Main search topics (monthly searches, India) |
|---|---|---|
| Grow | `/grow-coconut/` | coconut farming 2,900 · coconut cultivation 480 · coconut yield per acre 260 |
| Nutrition | `/nutrition-and-fertilizer/` | hub: coconut fertilizer 2,400 · coconut tree manure 210 |
| | `/coconut-fertilizer-schedule-and-calculator/` | tree fertilizer chart 260 · recommendation 170 · dose 70 · schedule |
| | `/coconut-nutrient-deficiency-and-yellowing/` | yellowing leaves · button shedding 50 · not bearing fruit |
| | `/organic-coconut-and-biostimulants/` | organic fertilizer 480 · coir pith compost 260 · neem cake 90 |
| Irrigation | `/irrigation-and-soil/` | coconut drip irrigation 90 |
| Pests | `/pests-and-diseases/` (hub) | |
| | `/pests-and-diseases/red-palm-weevil/` | 2,900 |
| | `/pests-and-diseases/coconut-bud-rot/` | 1,000 |
| | `/pests-and-diseases/coconut-eriophyid-mite/` | 590 |
| | `/pests-and-diseases/coconut-root-wilt/` | 590 |
| Varieties | `/varieties-and-planting/` (hub) | |
| | `/coconut-varieties/` | varieties in india 170 · hybrid 40 |
| | `/coconut-spacing-and-plants-per-acre/` | how many trees per acre 1,000 |
| Harvest | `/harvest-and-processing/` | copra, tender coconut |
| Income | `/intercropping-and-income/` | intercropping 140 · profit per acre 90 |
| Tools | `/farmer-tools/` | |
| Market | `/market-and-schemes/` | coconut development board 6,600 · schemes 170 |
| Ask | `/learn-and-ask/` | |
| | `/about/` | |

Not planned: price pages (coconut oil price, coconut price today). The demand is large but the intent is different. The market page shows dated, sourced data instead.

Volumes are Google Ads grouped variants. Do not add them up.

## 3. What I need from you, and when
1. Gemini research file. It decides every dose, table and calculator rule.
2. Immunity coconut leaflet. It goes into a separate, labelled "GBO programme" block, kept apart from the cited university recommendations.
3. A named technical reviewer for sign-off (on banana this is Gafar Laiya).
4. A GitHub repo for the site (empty `coconutfertilizer.in` repo) and a Cloudflare Pages project.
5. A Google Tag Manager ID if you want analytics (I left it out; banana's ID belongs to banana).

## 4. Decisions where I recommend a different order from the brief
- **Farm profile, records and reminders (Phase 3) need accounts and a database.** Everything before that can stay static HTML like banana, at near-zero running cost. I recommend we do not start Phase 3 until Phases 1 and 2 have real traffic.
- **The AI assistant (Phase 5).** The brief already says not before the knowledge is reviewed. On banana we paused it for the same reason. I agree.
- **Directories (nurseries, climbers, labs).** Every listing needs verification and a correction route. This is operations work, not just a build. I suggest starting with official bodies only (CPCRI, CDB, KVKs).
- **Market prices.** I will check which Agmarknet/eNAM data can be read legally and reliably before promising a live table. Until then the page links to the source with a date.
- **Languages.** English first. Tamil, Malayalam, Kannada and Hindi next, because that is where the measured search demand is. Gujarati has almost none.

## 5. Three cost options
I have not put rupee figures in, because I would be guessing. Tell me which option and I will price only what needs a paid service.

| | Lean | Recommended | Advanced |
|---|---|---|---|
| What | Static English site, calculators in plain JavaScript, no accounts | Lean, plus Tamil/Malayalam/Kannada/Hindi pages, market data fetch, PDF schedules, WhatsApp hand-off | Recommended, plus farm accounts and records, reminders, image diagnosis and AI assistant |
| Hosting | Cloudflare Pages (same as banana) | Same, plus a small scheduled job for market data | Adds a database and server functions |
| Recurring cost | Domain renewal only | Low (check usage) | Variable: database, messaging and AI per-use charges |
| Maintenance | Content review cycles | Content review plus data-feed checks | Ongoing moderation, support and abuse handling |
| Farmer value | Trusted reference and calculators | Wider reach, regional languages | Personal farm tracking and answers |

## 6. Risks I see
- **Scope.** The brief lists 23 deliverables. Done properly, that is months of content review, not a build task. The skeleton lets us publish page by page.
- **Evidence gaps.** Some answers may not exist in primary sources (for example universal thresholds for water quality). Pages will say "not verified" rather than invent a number.
- **Pesticide wording.** Same rule as banana: molecule names only, "as per label", checked against CIB&RC.
- **Biostimulant wording.** FCO 1985 Schedule VI: "supports", "promotes", "designed to". No yield guarantees.

## 7. Files delivered
- `coconutfertilizer.in/` site source (build.py, pages.py, src/styles.css, tools/check_dist.py)
- `docs/media-inventory.csv` (11 placeholders so far)
- This plan
