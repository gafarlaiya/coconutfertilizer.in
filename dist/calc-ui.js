/* Calculator form wiring. Uses textContent and DOM nodes only, so no user text is ever parsed as HTML. */
(function () {
  "use strict";
  var C = window.CocoCalc;
  var $ = function (id) { return document.getElementById(id); };
  var form = $("coco-form");
  if (!form || !C) return;

  function el(tag, text, cls) { var e = document.createElement(tag); if (text != null) e.textContent = text; if (cls) e.className = cls; return e; }
  function fmt(n, d) { return n.toLocaleString("en-IN", { minimumFractionDigits: d, maximumFractionDigits: d }); }

  function fillSelect(sel, items, valueKey, labelKey, selected) {
    sel.textContent = "";
    items.forEach(function (it) {
      var o = el("option", it[labelKey]); o.value = it[valueKey]; if (it[valueKey] === selected) o.selected = true; sel.appendChild(o);
    });
  }

  fillSelect($("preset"), Object.keys(C.PRESETS).map(function (k) { return { k: k, l: C.PRESETS[k].label }; }), "k", "l", "cpcri");
  fillSelect($("spacing"), Object.keys(C.SPACING).map(function (k) { return { k: k, l: C.SPACING[k].label }; }), "k", "l", "sq75_cpcri");
  var ageSel = $("age");
  for (var a = 1; a <= 10; a++) { var o = el("option", a === 10 ? "10 years or more" : a + (a === 1 ? " year" : " years")); o.value = a; ageSel.appendChild(o); }
  ageSel.value = "10";
  $("palms").value = C.SPACING.sq75_cpcri.acre;

  $("spacing").addEventListener("change", function () { $("palms").value = C.SPACING[$("spacing").value].acre; render(); });
  form.addEventListener("input", render);
  form.addEventListener("change", render);
  form.addEventListener("submit", function (e) { e.preventDefault(); render(); });

  function render() {
    var out = $("coco-out"); out.textContent = "";
    var preset = C.PRESETS[$("preset").value];
    var age = parseInt($("age").value, 10);
    var palms = parseFloat($("palms").value);
    if (!(palms > 0 && palms < 1000)) { out.appendChild(el("p", "Enter the number of palms per acre (between 1 and 999).", "calc-msg")); return; }
    var d = C.doseFor($("preset").value, age);
    if (!d) { out.appendChild(el("p", "This source gives no dose for a palm of this age. Choose another source or age.", "calc-msg")); return; }
    if (d.missing) { out.appendChild(el("p", "This source gives no separate dose for year " + age + " (its nearest listed age is year " + d.usedAge + "). Choose another source or age.", "calc-msg")); return; }
    var r = C.calculate({ N: d.npk[0], P: d.npk[1], K: d.npk[2], palms: palms, soilP: $("soilp").value, mode: $("mode").value, greenManure: $("gm").checked });

    out.appendChild(el("h3", "Your result"));
    out.appendChild(el("p", "Source: " + preset.label + " (" + preset.src + "). Published dose for this age: N " + d.npk[0] + " : P₂O₅ " + d.npk[1] + " : K₂O " + d.npk[2] + " g per palm per year." + (d.note ? " " + d.note : ""), "calc-src"));
    if (r.pFactor !== 1 || $("gm").checked) {
      var adj = [];
      if ($("gm").checked) adj.push("nitrogen reduced by 30% for basin green manure");
      if (r.pFactor === 0) adj.push("phosphate skipped because soil phosphorus is above 20 ppm");
      if (r.pFactor === 0.5) adj.push("phosphate halved because soil phosphorus is 10 to 20 ppm");
      out.appendChild(el("p", "Adjusted dose used: N " + Math.round(r.adjusted.N) + " : P₂O₅ " + Math.round(r.adjusted.P) + " : K₂O " + Math.round(r.adjusted.K) + " g per palm (" + adj.join("; ") + ").", "calc-src"));
    }
    var names = { urea: "Urea (46% N)", ssp: "Single super phosphate (16% P₂O₅)", dap: "DAP (18% N, 46% P₂O₅)", mop: "Muriate of potash (60% K₂O)" };
    var order = $("mode").value === "dap" ? ["dap", "urea", "mop"] : ["urea", "ssp", "mop"];
    var wrap = el("div", null, "tbl-wrap"), t = el("table", null, "tbl"), thead = el("thead"), hr = el("tr");
    ["Fertilizer", "kg per palm per year", "kg per acre per year (" + fmt(palms, 1) + " palms)"].forEach(function (h) { hr.appendChild(el("th", h)); });
    thead.appendChild(hr); t.appendChild(thead);
    var tb = el("tbody");
    order.forEach(function (k) {
      var tr = el("tr"); tr.appendChild(el("td", names[k])); tr.appendChild(el("td", fmt(r.perPalm[k], 2))); tr.appendChild(el("td", fmt(r.perAcre[k], 1))); tb.appendChild(tr);
    });
    t.appendChild(tb); wrap.appendChild(t); out.appendChild(wrap);
    out.appendChild(el("p", "When to apply: " + preset.splits, "calc-src"));
    out.appendChild(el("p", "Apply in the basin (basin sizes are below). The organic manure doses below are in addition to this.", "calc-src"));
    out.appendChild(el("p", "These are published recommendations, not a prescription for your garden. A soil and leaf test can change them.", "calc-warn"));
  }
  render();
})();
