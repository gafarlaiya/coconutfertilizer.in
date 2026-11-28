// node tests/calc.test.js : checks the calculator against the six worked examples in research-reference.md (section 17.2).
const C = require("../src/calc.js");
let fails = 0;
const near = (a, b, tol, msg) => { if (Math.abs(a - b) > tol) { fails++; console.log("FAIL", msg, "got", a.toFixed(2), "expected", b); } else console.log("ok  ", msg); };

function ex(name, o, perPalm, perAcre) {
  const r = C.calculate(o);
  Object.keys(perPalm).forEach(k => near(r.perPalm[k], perPalm[k], 0.01, `${name} ${k} kg/palm`));
  Object.keys(perAcre).forEach(k => near(r.perAcre[k], perAcre[k], 0.35, `${name} ${k} kg/acre`));   // research file rounds per-palm values first
}
ex("ex1 20-yr tall Kerala", { N: 500, P: 320, K: 1200, palms: 71.6, soilP: "low" }, { urea: 1.09, ssp: 2.0, mop: 2.0 }, { urea: 77.8, ssp: 143.2, mop: 143.2 });
ex("ex2 hybrid TN", { N: 1000, P: 500, K: 2000, palms: 70.8, soilP: "low" }, { urea: 2.17, ssp: 3.13, mop: 3.33 }, { urea: 153.9, ssp: 221.3, mop: 236.0 });
ex("ex3 dwarf Karnataka triangular", { N: 500, P: 320, K: 1200, palms: 80.1, soilP: "low" }, { urea: 1.09, ssp: 2.0, mop: 2.0 }, { urea: 87.1, ssp: 160.2, mop: 160.2 });
ex("ex4 young 2-yr", { N: 160, P: 120, K: 405, palms: 71.6, soilP: "low" }, { urea: 0.35, ssp: 0.75, mop: 0.68 }, { urea: 24.9, ssp: 53.7, mop: 48.3 });
ex("ex5 hybrid Konkan DAP mode", { N: 1000, P: 500, K: 2000, palms: 71.6, soilP: "low", mode: "dap" }, { dap: 1.09, urea: 1.75, mop: 3.33 }, { dap: 77.8, urea: 125.2, mop: 238.5 });
ex("ex6 INM green manure", { N: 500, P: 320, K: 1200, palms: 71.6, soilP: "low", greenManure: true }, { urea: 0.76, ssp: 2.0, mop: 2.0 }, { urea: 54.5, ssp: 143.2, mop: 143.2 });

// soil P rule (research section 17.1)
near(C.calculate({ N: 500, P: 320, K: 1200, palms: 1, soilP: "high" }).perPalm.ssp, 0, 1e-9, "soil P > 20 ppm gives no phosphate");
near(C.calculate({ N: 500, P: 320, K: 1200, palms: 1, soilP: "mid" }).perPalm.ssp, 1.0, 1e-9, "soil P 10-20 ppm halves phosphate");
near(C.calculate({ N: 500, P: 320, K: 1200, palms: 1, soilP: "unknown" }).perPalm.ssp, 2.0, 1e-9, "unknown soil P applies the full dose");
// DAP mode with no P never goes negative
near(C.calculate({ N: 500, P: 320, K: 1200, palms: 1, soilP: "high", mode: "dap" }).perPalm.urea, 1.087, 0.001, "DAP mode, P skipped: all N from urea");

// presets and ages
const d = (p, a) => C.doseFor(p, a);
near(d("cpcri", 1).npk[2], 135, 0, "CPCRI year 1 K2O");
near(d("cpcri", 2).npk[0], 160, 0, "CPCRI year 2 N");
near(d("cpcri", 3).npk[1], 240, 0, "CPCRI year 3 P2O5");
near(d("cpcri", 9).npk[2], 1200, 0, "CPCRI year 9 uses adult dose");
near(d("tnau", 4).npk[0], 420, 0, "TNAU year 4 N");
near(d("tnau", 6).npk[0], 560, 0, "TNAU year 6 uses 5th-year-onwards dose");
near(d("kau_good", 2).npk[0], 334, 0, "KAU year 2 N");
if (!d("bskkv_improved", 4).missing) { fails++; console.log("FAIL BSKKV year 4 must report no dose"); } else console.log("ok   BSKKV year 4 reports no published dose");
near(d("bskkv_hybrid", 6).npk[2], 2000, 0, "BSKKV hybrid year 6 K2O");
if (d("hybrid", 2) !== null) { fails++; console.log("FAIL hybrid preset must not cover year 2"); } else console.log("ok   hybrid preset does not cover young palms");
if (d("cpcri", 0) !== null) { fails++; console.log("FAIL age 0"); } else console.log("ok   age below 1 returns null");

console.log(fails ? `\n${fails} FAILED` : "\nall passed");
process.exit(fails ? 1 : 0);
