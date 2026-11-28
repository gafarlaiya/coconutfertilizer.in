// node tests/calc.test.js : checks the calculator against the six worked examples in research-reference.md (section 17.2).
const C = require("../src/calc.js");
let fails = 0;
const near = (a, b, tol, msg) => { if (Math.abs(a - b) > tol) { fails++; console.log("FAIL", msg, "got", a.toFixed(2), "expected", b); } else console.log("ok  ", msg); };

function ex(name, o, perPalm, perAcre) {
  const r = C.calculate(o);
  Object.keys(perPalm).forEach(k => near(r.perPalm[k], perPalm[k], 0.01, `${name} ${k} kg/palm`));
  Object.keys(perAcre).forEach(k => near(r.perAcre[k], perAcre[k], 0.35, `${name} ${k} kg/acre`));   // research file rounds per-palm values first
}
const P1 = C.SPACING.sq75.acre;
ex("ex1 adult tall", { N: 500, P: 320, K: 1200, palms: P1 }, { urea: 1.087, ssp: 2.0, mop: 2.0 }, { urea: 1.087 * P1, ssp: 2.0 * P1, mop: 2.0 * P1 });
ex("ex2 hybrid", { N: 1000, P: 500, K: 2000, palms: P1 }, { urea: 2.174, ssp: 3.125, mop: 3.333 }, { urea: 2.174 * P1, ssp: 3.125 * P1, mop: 3.333 * P1 });
ex("ex4 young 2-yr", { N: 160, P: 120, K: 405, palms: P1 }, { urea: 0.348, ssp: 0.75, mop: 0.675 }, { urea: 0.348 * P1, ssp: 0.75 * P1, mop: 0.675 * P1 });
// DAP cross-contribution: DAP N must reduce urea
const dr = C.calculate({ N: 1000, P: 500, K: 2000, palms: 1, mode: "dap" });
near(dr.perPalm.dap, 1.087, 0.001, "DAP kg for 500 g P2O5");
near(dr.perPalm.urea, 1.7486, 0.001, "urea reduced by DAP nitrogen");
near(dr.supplied.N, 1000, 0.5, "DAP mode supplies the full N target");
near(dr.supplied.P, 500, 0.5, "DAP mode supplies the full P2O5 target");
// DAP oversupply warning (young palm with high P relative to N)
const ov = C.calculate({ N: 50, P: 200, K: 100, palms: 1, mode: "dap" });
if (!ov.warnings.length) { fails++; console.log("FAIL DAP N oversupply must warn"); } else console.log("ok   DAP N oversupply warns");
// No hidden adjustments: soil-P and green-manure options must not change the result
const base = C.calculate({ N: 500, P: 320, K: 1200, palms: 1 });
const adj = C.calculate({ N: 500, P: 320, K: 1200, palms: 1, soilP: "high", greenManure: true });
near(adj.perPalm.ssp, base.perPalm.ssp, 1e-12, "soil P option does not change phosphate");
near(adj.perPalm.urea, base.perPalm.urea, 1e-12, "green manure option does not reduce urea");
// spacing geometry
near(C.SPACING.sq75.ha, 177.78, 0.01, "7.5 m square palms/ha");
near(C.SPACING.sq75.acre, 71.95, 0.01, "7.5 m square palms/acre");
near(C.SPACING.tri75.ha, 205.28, 0.01, "7.5 m triangular palms/ha");
near(C.SPACING.tri75.acre, 83.08, 0.01, "7.5 m triangular palms/acre");
near(C.SPACING.sq9.acre, 49.97, 0.01, "9 m square palms/acre");
// CPCRI fertigation arithmetic (documented discrepancy)
const one = { N: 70 * 0.46 + 60 * 0.18, P: 60 * 0.46, K: 170 * 0.6 };
near(one.N * 7, 301, 0.5, "7 applications N"); near(one.P * 7, 193.2, 0.5, "7 applications P2O5"); near(one.K * 7, 714, 0.5, "7 applications K2O");
near(one.N * 6, 258, 0.5, "6 applications N"); near(one.K * 6, 612, 0.5, "6 applications K2O");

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
