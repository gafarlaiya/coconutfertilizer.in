# Calculator specification (current state and gap to brief)

## Implemented (src/calc.js, src/calc-ui.js)
- Inputs: source preset, palm age (1 to 10+), spacing, living palms per acre, fertilizer set (urea + SSP + MOP, or DAP + urea + MOP).
- Presets: ICAR-CPCRI/CDB, TNAU, KAU (good and average), hybrid (KAU/TNAU), BSKKV improved and hybrid. Each shows source and splits. Ages with no published dose return "no dose", never a guess.
- Formulas: product g = nutrient g / (grade / 100). DAP: kg DAP = P2O5 / 0.46; N from DAP = 0.18 x DAP; urea covers only the remaining N. Oversupply warning if DAP N exceeds the target.
- No soil-P adjustment, no green-manure credit, no organic credit.
- Outputs: per palm and per acre quantities, selected source and splits, warning that results are calculated from a published recommendation, not a prescription.

## Not yet implemented (from the brief)
Compound NPK and SOP products and editable grades; whole-farm totals separate from per-acre; split-wise quantities and bag counts; cost from user prices; nutrient-balance table; soil/leaf test inputs; layout types beyond five presets; dataset file separate from code with source IDs and verified flag; print/download.

## Gate
Presets are labelled as institutional recommendations taken from a secondary research file. None has been re-read in its original PDF. Until the reviewer confirms each, the page stays noindex.
