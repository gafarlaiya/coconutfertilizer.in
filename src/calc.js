/* Coconut fertilizer calculator: pure functions, no DOM. Doses are g nutrient per palm per year as published by each institution
   (research-reference.md, section 8a). Conversions: Urea 46% N, SSP 16% P2O5, DAP 18% N + 46% P2O5, MOP 60% K2O (section 17.1). */
(function (root) {
  "use strict";

  // age: palm age in years (key "4" means "4th year onwards" unless the preset says otherwise). Values are [N, P2O5, K2O] g/palm/yr.
  var PRESETS = {
    cpcri: {
      label: "ICAR-CPCRI / CDB: tall palm (rainfed or irrigated)", src: "CPCRI/CDB, 2020",
      ages: { 1: [50, 40, 135], 2: [160, 120, 405], 3: [330, 240, 810], 4: [500, 320, 1200] }, last: 4,
      note: { 1: "The Year 1 dose is the first application at 3 months after planting.", 4: "Fourth year onwards." },
      splits: "Rainfed: 2 splits (1/3 in May to June, 2/3 in September to October). Irrigated: 4 equal splits (March, June, September, December)."
    },
    tnau: {
      label: "TNAU: tall palm", src: "TNAU; TN Crop Production Guide",
      ages: { 1: [0, 0, 0], 2: [140, 80, 300], 3: [280, 160, 600], 4: [420, 240, 900], 5: [560, 320, 1200] }, last: 5,
      note: { 1: "TNAU gives 10 kg compost at 6 months and no chemical NPK in Year 1.", 5: "Fifth year onwards." },
      splits: "2 splits (June to July and December to January). Irrigated: 3 to 4 splits. Drip: 75% of the recommended dose."
    },
    kau_good: {
      label: "KAU: tall palm, good management", src: "KAU Package of Practices, 2011",
      ages: { 1: [167, 107, 400], 2: [334, 214, 800], 3: [500, 320, 1200] }, last: 3,
      note: { 1: "KAU also gives 50:32:120 g at 3 months after planting; the Year 1 value is for the year.", 3: "Third year onwards. KAU adds 10 g N, 5 g P2O5 and 15 g K2O for every nut above 100 per palm per year." },
      splits: "Rainfed: 2 splits (1/3 in April to June, 2/3 in September to October). Irrigated: 3 to 4 splits."
    },
    kau_avg: {
      label: "KAU: tall palm, average management", src: "KAU Package of Practices, 2011",
      ages: { 3: [340, 170, 680] }, last: 3, note: { 3: "Adult palm." },
      splits: "Rainfed: 2 splits (1/3 in April to June, 2/3 in September to October). Irrigated: 3 to 4 splits."
    },
    hybrid: {
      label: "Hybrid palm, irrigated (KAU, TNAU)", src: "KAU PoP, 2011; TNAU",
      ages: { 4: [1000, 500, 2000] }, last: 4, note: { 4: "Adult palm. TNAU allows 75% of this dose through fertigation." },
      splits: "3 to 4 equal splits."
    },
    hybrid_rainfed: {
      label: "Hybrid palm, rainfed (KAU)", src: "KAU PoP, 2011",
      ages: { 4: [500, 320, 1200] }, last: 4, note: { 4: "Adult palm." }, splits: "2 splits."
    },
    bskkv_improved: {
      label: "Dr. BSKKV Dapoli: improved (tall) palm", src: "Shinde et al., Indian Coconut Journal, 2021",
      ages: { 1: [200, 100, 200], 2: [400, 200, 400], 3: [600, 300, 600], 5: [1000, 500, 1000] }, last: 5,
      note: { 5: "Fifth year onwards. The source gives no separate Year 4 dose." },
      splits: "3 splits: June (1/3 of N and K, all P, plus FYM), October and February (2/3 of N and K)."
    },
    bskkv_hybrid: {
      label: "Dr. BSKKV Dapoli: hybrid palm", src: "Shinde et al., Indian Coconut Journal, 2021",
      ages: { 1: [200, 100, 400], 2: [400, 200, 800], 3: [600, 300, 1200], 5: [1000, 500, 2000] }, last: 5,
      note: { 5: "Fifth year onwards. The source gives no separate Year 4 dose." },
      splits: "3 splits: June (1/3 of N and K, all P, plus FYM), October and February (2/3 of N and K)."
    }
  };

  // Theoretical palms per hectare come from geometry. Sources print rounded or different figures (srcHa), shown next to ours.
  // Square: 10000/(row x plant). Triangular: 10000/(0.8660254 x s^2). Theoretical only: not the farmer's living palm count.
  var HA_PER_ACRE = 2.47105;
  var SPACING = {
    sq75: { label: "7.5 x 7.5 m square", ha: 10000 / (7.5 * 7.5), src: "CPCRI/CDB print 177 palms/ha; TNAU prints 175" },
    tri75: { label: "7.5 m triangular", ha: 10000 / (0.8660254 * 7.5 * 7.5), src: "CPCRI/KAU print 198 palms/ha, which does not match geometry at 7.5 m; reviewer to confirm" },
    sq9: { label: "9 x 9 m square", ha: 10000 / (9 * 9), src: "CPCRI prints 124 palms/ha" },
    hedge1: { label: "Single hedge 5 x 9 m", ha: 10000 / (5 * 9), src: "KAU prints 220 palms/ha for 5 x 9 to 10 m" },
    hedge2: { label: "Double hedge 5 x 5 x 9 m", ha: 10000 / (5 * 14 / 2), src: "KAU prints 280 palms/ha" }
  };
  Object.keys(SPACING).forEach(function (k) { SPACING[k].acre = SPACING[k].ha / HA_PER_ACRE; });

  function doseFor(presetKey, age) {
    var p = PRESETS[presetKey];
    if (!p) return null;
    var keys = Object.keys(p.ages).map(Number).sort(function (a, b) { return a - b; });
    var a = Math.floor(Number(age));
    if (!(a >= 1)) return null;
    var use = null;
    for (var i = 0; i < keys.length; i++) if (keys[i] <= a) use = keys[i];
    if (use === null) return null;                       // younger than the first age the source covers
    if (use === p.last && a >= p.last) use = p.last;
    // Between listed ages (e.g. BSKKV Year 4) the source gives no dose: report none rather than guess.
    if (use !== a && a < p.last) return { missing: true, usedAge: use };
    return { npk: p.ages[use].slice(), usedAge: use, note: p.note[use] || "" };
  }

  // Nutrient balance. Doses are the published g nutrient per palm per year, applied exactly. No soil-P factor and no green-manure
  // credit is applied: neither has a verified, applicable basis (see docs/review/correction-matrix.md).
  function calculate(o) {
    var N = o.N, P = o.P, K = o.K, palms = o.palms;
    var perPalm = {}, warnings = [], supplied = { N: 0, P: 0, K: 0 };
    if (o.mode === "dap") {
      var dap = P / 0.46 / 1000;                      // kg DAP to meet the P2O5 target
      var nFromDap = 0.18 * dap * 1000;               // g N that DAP brings
      perPalm.dap = dap;
      var nLeft = N - nFromDap;
      if (nLeft < 0) { warnings.push("DAP alone supplies more nitrogen (" + Math.round(nFromDap) + " g) than the " + N + " g target. Use single super phosphate instead."); nLeft = 0; }
      perPalm.urea = nLeft / 0.46 / 1000;
      perPalm.mop = K / 0.60 / 1000;
      supplied.N = nFromDap + perPalm.urea * 460; supplied.P = dap * 460; supplied.K = perPalm.mop * 600;
    } else {
      perPalm.urea = N / 0.46 / 1000;
      perPalm.ssp = P / 0.16 / 1000;
      perPalm.mop = K / 0.60 / 1000;
      supplied.N = N; supplied.P = P; supplied.K = K;
    }
    var perAcre = {};
    Object.keys(perPalm).forEach(function (k) { perAcre[k] = perPalm[k] * palms; });
    return { target: { N: N, P: P, K: K }, supplied: supplied, warnings: warnings, perPalm: perPalm, perAcre: perAcre, palms: palms };
  }

  var api = { PRESETS: PRESETS, SPACING: SPACING, doseFor: doseFor, calculate: calculate };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.CocoCalc = api;
})(typeof self !== "undefined" ? self : this);
