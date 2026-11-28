# Full site audit (28 Nov 2026)

Inspected: all Python sources, generated pages for the 8 guides and the fertilizer page, calculator and tests, build checks, redirects, headers, robots, sitemap (empty), media inventory. Not inspected: live-site analytics or Search Console (no access), original PDFs for most doses (several fetches were blocked), pages that are still skeletons beyond their question lists.

Findings and actions are in docs/conflicts-and-decisions.md, docs/content-inventory.csv and docs/evidence-register.csv. Headline results:
- 9 pages are substantive drafts; 17 remain skeletons.
- All pages are noindex and absent from the sitemap, as intended.
- Calculator tests pass, but they now test corrected rules, not the earlier draft.
- Build checks pass: valid JSON-LD, no broken links or anchors, strict CSP intact.
- The main risk is that most doses come from a secondary research file, not the original publications.
