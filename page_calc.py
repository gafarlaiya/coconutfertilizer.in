"""Content for /coconut-fertilizer-schedule-and-calculator/. Every figure comes from research-reference.md (section numbers in comments).
Nothing here is original agronomy: it restates cited institutional recommendations. Page stays draft until a named reviewer signs it off."""
import html

esc = html.escape
PATH = "/coconut-fertilizer-schedule-and-calculator/"
TITLE = "Coconut Fertilizer Schedule and Per-Palm Calculator | CoconutFertilizer.in"
DESC = "Coconut fertilizer doses per palm and per acre from ICAR-CPCRI, CDB, TNAU, KAU and BSKKV, with a calculator from nutrient dose to urea, SSP and potash."


def table(head, rows, cls="tbl"):
    h = "".join(f"<th>{c}</th>" for c in head)
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tbl-wrap"><table class="{cls}"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'


FAQ = [
    ("What is the standard NPK fertilizer dose for an adult coconut palm?",
     "An adult tall coconut palm needs 500 g nitrogen, 320 g P2O5 and 1,200 g K2O per year, in two or more splits (ICAR-CPCRI and Coconut Development Board, 2020). TNAU gives 560:320:1,200 g, and irrigated hybrids are given 1,000:500:2,000 g (KAU, TNAU)."),
    ("How much urea, SSP and MOP should I apply per coconut palm?",
     "For 500:320:1,200 g, that works out to about 1.09 kg urea, 2.00 kg single super phosphate and 2.00 kg muriate of potash per palm per year (ICAR-CPCRI and CDB, 2020)."),
    ("What is the fertilizer dose for hybrid coconut?",
     "Irrigated hybrids are given 1,000 g N, 500 g P2O5 and 2,000 g K2O per palm per year in 3 to 4 equal splits; rainfed hybrids 500:320:1,200 g in 2 splits (KAU Package of Practices, 2011; TNAU)."),
    ("How far from the trunk should fertilizer be applied?",
     "Apply it in a circular basin of 1.8 to 2.0 m radius and 10 to 20 cm depth for palms from year 3 onwards (ICAR-CPCRI North East manual, 2023). Over 73% of active roots lie within 2.0 m of the trunk (Malhotra et al., 2017)."),
    ("When can I skip phosphorus fertilizer?",
     "ICAR-CPCRI recommends skipping phosphatic fertilizer when available soil phosphorus is above 20 ppm; KAU gives a lower limit of 10 ppm P2O5."),
    ("Can common salt replace potash in coconut?",
     "KAU allows common salt to replace up to 50% of the K2O in Kerala laterite soils, but ICAR-CPCRI cautions that it is not a full substitute for muriate of potash (KAU PoP, 2011; Bopaiah et al., 1996)."),
    ("How much organic manure does a coconut palm need?",
     "An adult palm is given 50 kg farmyard manure or compost, or 10 to 20 kg vermicompost, per year in the basin (ICAR-CPCRI and CDB, 2020)."),
    ("Can green manure reduce the urea I apply?",
     "Sowing 100 g cowpea or sunnhemp per basin at monsoon onset can replace up to 30% of the chemical nitrogen (CDB Indian Coconut Journal, July 2018)."),
]


def form():
    return """<form id="coco-form" class="calc" autocomplete="off">
<div class="calc-grid">
<label>Whose recommendation?<select id="preset"></select></label>
<label>Palm age<select id="age"></select></label>
<label>Spacing<select id="spacing"></select></label>
<label>Palms per acre<input id="palms" type="number" inputmode="decimal" min="1" max="999" step="0.1"></label>
<label>Soil test: available phosphorus<select id="soilp"><option value="unknown">I have no soil test</option><option value="low">Below 10 ppm</option><option value="mid">10 to 20 ppm</option><option value="high">Above 20 ppm</option></select></label>
<label>Fertilizers I will use<select id="mode"><option value="straight">Urea + SSP + MOP</option><option value="dap">DAP + Urea + MOP</option></select></label>
</div>
<label class="calc-check"><input id="gm" type="checkbox"> I grow cowpea or sunnhemp in the basin and incorporate it (CPCRI: replaces up to 30% of nitrogen)</label>
<noscript><p class="calc-msg">The calculator needs JavaScript. The tables below give the same doses.</p></noscript>
</form>
<div id="coco-out" class="calc-out" aria-live="polite"></div>"""


def body():
    adult = table(
        ["Institution", "Palm and condition", "N", "P₂O₅", "K₂O", "Splits and months"],
        [
            ["ICAR-CPCRI / CDB (2020)", "Tall, rainfed", "500", "320", "1,200", "2 splits: 1/3 May to June, 2/3 September to October"],
            ["ICAR-CPCRI / CDB (2020)", "Tall, irrigated", "500", "320", "1,200", "4 equal splits: March, June, September, December"],
            ["ICAR-CPCRI (2026)", "Drip fertigation at 50% of the recommended dose", "250", "160", "600", "6 to 7 splits (70 g urea + 60 g DAP + 170 g MOP, 7 times)"],
            ["TNAU", "Tall, fifth year onwards", "560", "320", "1,200", "2 splits (June to July, December to January); irrigated 3 to 4; drip at 75% of the dose"],
            ["TNAU", "Hybrid, coastal Tamil Nadu", "1,000", "500", "2,000", "3 to 4 splits if irrigated; 75% through fertigation"],
            ["TNAU Aliyarnagar (2013)", "Dwarf x Tall hybrid, half the N as vermicompost", "1,000", "250", "1,000", "Split application"],
            ["KAU (2011)", "Tall, average management", "340", "170", "680", "Rainfed 2 splits; irrigated 3 to 4"],
            ["KAU (2011)", "Tall, good management", "500", "320", "1,200", "Same, plus 10 g N, 5 g P₂O₅, 15 g K₂O per nut above 100 per year"],
            ["KAU (2011)", "Hybrid, irrigated / rainfed", "1,000 / 500", "500 / 320", "2,000 / 1,200", "Irrigated 3 to 4 splits; rainfed 2"],
            ["UAS Bengaluru (2024)", "Tall (4th year on) / hybrid (zone 4)", "500 / 1,000", "320 / 250", "1,200 / 1,000", "2 splits: pre-monsoon 170:120:400, post-monsoon 330:200:800 (tall)"],
            ["Dr. BSKKV Dapoli (2021)", "Improved / hybrid (5th year on)", "1,000 / 1,000", "500 / 500", "1,000 / 2,000", "3 splits: June, October, February"],
        ])
    ages = table(
        ["Palm age", "ICAR-CPCRI / CDB", "KAU", "TNAU", "Dr. BSKKV (improved / hybrid)"],
        [
            ["Year 1", "50 : 40 : 135 at 3 months", "167 : 107 : 400 (50:32:120 at 3 months)", "Compost only (10 kg at 6 months)", "200:100:200 / 200:100:400"],
            ["Year 2", "160 : 120 : 405 (1/3 of adult)", "334 : 214 : 800", "140 : 80 : 300 + 20 kg manure", "400:200:400 / 400:200:800"],
            ["Year 3", "330 : 240 : 810 (2/3 of adult)", "500 : 320 : 1,200", "280 : 160 : 600 + 30 kg manure", "600:300:600 / 600:300:1,200"],
            ["Year 4", "500 : 320 : 1,200", "500 : 320 : 1,200", "420 : 240 : 900", "Not given"],
            ["Year 5 onwards", "500 : 320 : 1,200", "500 : 320 : 1,200", "560 : 320 : 1,200", "1,000:500:1,000 / 1,000:500:2,000"],
        ])
    examples = table(
        ["#", "Scenario", "Palms per acre", "Dose (g N : P₂O₅ : K₂O per palm)", "Per palm (kg per year)", "Per acre (kg per year)"],
        [
            ["1", "20-year tall palm, Kerala laterite, rainfed (soil P below 10 ppm)", "71.6", "500 : 320 : 1,200", "1.09 urea + 2.00 SSP + 2.00 MOP", "77.8 urea + 143.2 SSP + 143.2 MOP"],
            ["2", "Adult hybrid, Tamil Nadu red soil, irrigated (TNAU)", "70.8", "1,000 : 500 : 2,000", "2.17 urea + 3.13 SSP + 3.33 MOP", "153.9 urea + 221.3 SSP + 236.0 MOP"],
            ["3", "Adult dwarf for tender nuts, coastal Karnataka, triangular spacing", "80.1", "500 : 320 : 1,200", "1.09 urea + 2.00 SSP + 2.00 MOP", "87.1 urea + 160.2 SSP + 160.2 MOP"],
            ["4", "Young 2-year tall palm, rainfed", "71.6", "160 : 120 : 405", "0.35 urea + 0.75 SSP + 0.68 MOP", "24.9 urea + 53.7 SSP + 48.3 MOP"],
            ["5", "Irrigated hybrid, Konkan, using DAP (BSKKV)", "71.6", "1,000 : 500 : 2,000", "1.09 DAP + 1.75 urea + 3.33 MOP", "77.8 DAP + 125.2 urea + 238.5 MOP"],
            ["6", "Tall palm with basin green manure and 20 kg vermicompost (CPCRI 30% nitrogen credit)", "71.6", "350 : 320 : 1,200", "0.76 urea + 2.00 SSP + 2.00 MOP", "54.5 urea + 143.2 SSP + 143.2 MOP"],
        ])
    basin = table(["Palm age", "Basin radius", "Basin depth"],
                  [["Year 1", "1.0 m", "40 cm"], ["Year 2", "1.5 m", "30 cm"], ["Year 3 to adult", "1.8 to 2.0 m", "10 to 20 cm"]])
    faq = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in FAQ)
    return f"""<div class="container reading section">
<h1>Coconut Fertilizer Schedule and Per-Palm Calculator</h1>
<div class="draft"><b>Draft for review.</b> Every number on this page comes from the cited institution. A named technical reviewer has not yet signed it off, so it is hidden from search engines. Pesticide advice is not on this page.</div>
<div class="answer"><b>Direct answer.</b> ICAR-CPCRI, the Coconut Development Board, KAU and UAS Bengaluru recommend 500 g nitrogen, 320 g P₂O₅ and 1,200 g K₂O per adult tall palm per year. TNAU gives 560 : 320 : 1,200 g. Irrigated hybrids are given 1,000 : 500 : 2,000 g (KAU, TNAU). Coconut is a heavy potassium feeder, so potash is the largest part of the dose. Use the calculator below to turn a dose into kilograms of urea, SSP, DAP and potash.</div>
<h2 id="calculator">Calculator: from dose to fertilizer bags</h2>
<p>Pick the institution whose advice fits your state, the palm age and your spacing. The calculator uses that institution's published dose for that age. It does not invent doses.</p>
{form()}
<p class="small">Conversions: urea 46% N, SSP 16% P₂O₅, DAP 18% N and 46% P₂O₅, MOP 60% K₂O (ICAR-CPCRI and CDB; Fertiliser Control Order 1985). Soil phosphorus rule: skip phosphate above 20 ppm, half dose at 10 to 20 ppm, full dose below 10 ppm (ICAR-CPCRI, as summarised in our research file; reviewer to confirm the middle band).</p>

<h2 id="institutions">What each institution recommends for adult palms (g per palm per year)</h2>
<p>The institutions do not give identical numbers. That is normal: they work in different soils and climates. Follow the one closest to your region and test your soil.</p>
{adult}
<p class="small">Sources: ICAR-CPCRI and CDB (2020, 2026); TNAU and Tamil Nadu Crop Production Guide; KAU Package of Practices (2011); UAS Bengaluru (2024); Shinde et al., Indian Coconut Journal (2021); Malhotra et al., Indian Journal of Agricultural Sciences (2017).</p>

<h2 id="by-age">Young palms need a lower dose</h2>
<p>Do not use the adult dose on young palms. The doses below are g N : P₂O₅ : K₂O per palm per year.</p>
{ages}

<h2 id="timing">When and where to apply</h2>
<ul>
<li><b>Rainfed palms:</b> two splits, one third at the start of the south-west monsoon (May to June) and two thirds after the monsoon (September to October) (CPCRI and CDB, 2020).</li>
<li><b>Irrigated palms:</b> three or four splits (CPCRI: March, June, September, December).</li>
<li><b>Basin:</b> apply inside the basin and irrigate straight away if the soil is dry (ICAR-CPCRI North East manual, 2023).</li>
</ul>
{basin}

<h2 id="organic">Organic manure that goes with the fertilizer</h2>
<ul>
<li><b>Farmyard manure or compost:</b> 50 kg per adult palm per year in the basin; 10, 20, 30, 40 and 50 kg in years 1 to 5 (TNAU, BSKKV, CPCRI and CDB).</li>
<li><b>Vermicompost:</b> 10 to 20 kg per palm per year (CPCRI and CDB).</li>
<li><b>Green manure:</b> sow 100 g cowpea or sunnhemp per basin in May to June and incorporate it at flowering (August to September). This can replace up to 30% of nitrogen (CDB, 2018; Malhotra et al., 2017).</li>
<li><b>Coir pith compost:</b> 25 kg per palm per year (KAU, 2011).</li>
<li><b>Husk burial:</b> 100 to 300 husks per palm, concave side up, in 1.5 to 2.0 m trenches; the moisture effect lasts several years (KAU, 2011; CDB, April 2025).</li>
</ul>

<h2 id="soil-test">Test before you spend</h2>
<p>ICAR-CPCRI recommends testing the soil and the 14th frond every three years. The result can remove a nutrient from the plan (for example phosphate when soil phosphorus is high) or show a deficiency that needs its own correction. Boron and magnesium doses are on the yellowing and deficiency page, not here.</p>

<h2 id="worked">Six worked examples</h2>
<p>The calculator above reproduces each of these.</p>
{examples}

<h2 id="differ">Where the sources differ</h2>
<ul>
<li>For adult talls, CPCRI, CDB, KAU and UAS Bengaluru give 500:320:1,200 g, TNAU gives 560:320:1,200 g, and BSKKV Dapoli gives 1,000:500:1,000 g.</li>
<li>Drip fertigation: CPCRI shows parity at 50% of the recommended dose; TNAU and AICRP Arasikere use 75%.</li>
<li>Palms per acre at 7.5 x 7.5 m: 71.6 (CPCRI, CDB) or 70.8 (TNAU), because the sources round hectare counts differently.</li>
</ul>

<h2 id="faq">Common questions</h2>
<div class="faq">{faq}</div>

<h2>GBO crop programme</h2>
<div class="notice">Gujarat Bio Organics' Immunity programme for coconut will appear here as a separate block, clearly marked as GBO's own programme, apart from the university recommendations above. Pending the product leaflet.</div>

<h2 id="sources">Sources and reviewer</h2>
<ul class="small">
<li>ICAR-CPCRI and Coconut Development Board (2020). Cultivation Practices for Coconut.</li>
<li>ICAR-CPCRI (2026). Research Achievements: Crop Production and Varieties. Technical Bulletin TB-104 (2016); North East manual (2023).</li>
<li>Coconut Development Board. Indian Coconut Journal, July 2018 and April 2025.</li>
<li>TNAU Agritech Portal and Tamil Nadu Crop Production Guide; TNAU Aliyarnagar (2013).</li>
<li>Kerala Agricultural University (2011). Package of Practices: Crops.</li>
<li>UAS Bengaluru (2024). Technologies included in the Package of Practices.</li>
<li>Shinde et al. (2021), Indian Coconut Journal. Malhotra et al. (2017), Indian Journal of Agricultural Sciences.</li>
<li>Ministry of Agriculture and Farmers Welfare. Fertiliser Control Order 1985.</li>
</ul>
<p class="small"><b>Author:</b> Gujarat Bio Organics editorial team. <b>Technical reviewer:</b> Gafar Laiya, Founder and CEO, Gujarat Bio Organics (sign-off pending). <b>Last reviewed:</b> not yet reviewed. Links to each source document are being added.</p>
<h2>Related</h2>
<div class="related"><a href="/nutrition-and-fertilizer/">Nutrition and fertilizer</a><a href="/coconut-nutrient-deficiency-and-yellowing/">Yellowing and deficiencies</a><a href="/organic-coconut-and-biostimulants/">Organic and biostimulants</a><a href="/coconut-spacing-and-plants-per-acre/">Palms per acre</a></div>
</div>"""


def schemas(site):
    return [
        {"@type": "WebApplication", "name": "Coconut fertilizer calculator", "url": site + PATH, "applicationCategory": "UtilitiesApplication",
         "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"}, "inLanguage": "en-IN"},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
    ]
