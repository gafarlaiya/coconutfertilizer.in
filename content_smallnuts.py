from article import table, callout, steps, checks, cards

PATH = "/coconut-small-nuts-and-poor-nut-size/"
KICKER = "Problem guide"
H1 = "Small Coconut Nuts and Poor Nut Size: Why It Happens and How to Improve It"
TITLE = "Small Coconut Nuts: Causes of Poor Nut Size and Fixes | CoconutFertilizer.in"
DESC = "Coconut nuts staying small, light or barren? Compare potassium and boron shortage, drought, mites and root disease, then follow a sourced fix plan."
HERO = ("Side by side comparison of a full-sized coconut and a small, light coconut from the same garden", "Two nuts of the same age on a plain background with a ruler; second shot of the husk and shell cut open.")
QUICK = ("Small or light nuts most often come from potassium and boron shortage, water stress during nut filling, crowded palms, or pests and disease on the nut or root. "
         "TNAU's remedy for barren or small nuts is an extra 2 kg of muriate of potash and about 200 g of borax per palm per year for three years, on top of the normal dose. "
         "Confirm with a soil or leaf test first, because boron is harmful if overdone.")

SECTIONS = [
("what", "What counts as a small nut?", """
<p>Nut size varies by variety before management even comes into it. Dwarfs, talls and hybrids carry nuts of different size, and tender-coconut varieties are bred for water, not copra. Start by comparing like with like: the same variety, the same age and the same position on the bunch. If your palms once gave larger nuts, or if neighbouring palms of the same variety do better, you have a management problem. If every palm has always carried small nuts, you may simply have a variety whose size is smaller than you expected.</p>
<p>Three signs usually mean trouble. The first is a husk that is thin or poorly filled. The second is little water or thin kernel when you open a nut of the right age. The third is nuts that stay small and then fall early. Nuts that are empty or have a very thin kernel are called barren nuts, and they are often reported together with potassium and boron shortage (TNAU; research summary of CPCRI and CDB).</p>
<p>Because filling a nut takes many months, a problem in one season shows up in nut size several months later. That time lag is why farmers often fix the wrong thing, such as spraying after the damage is already set.</p>"""),
("causes", "Main causes of small and barren nuts", """
""" + cards([
    ("Nutrition", "Potassium shortage", "Potash drives nut filling and size. Under-dosing potash is the most common reason a palm that flowers well still gives poor nuts. The standard adult dose is 1,200 g K<sub>2</sub>O per year (ICAR-CPCRI and CDB, 2020)."),
    ("Nutrition", "Boron shortage", "The research summary gives soil boron below 0.3 ppm or leaf boron below 10 ppm as the diagnostic marks for small and barren nuts. CPCRI describes boron deficiency causing malformation of nuts."),
    ("Water", "Drought during filling", "A dry spell while the nut is filling cuts size and weight. Regular irrigation and moisture conservation are the main remedy."),
    ("Crowding", "Thick population and shade", "TNAU notes that low yield in most gardens comes from thick population, lack of manuring and lack of irrigation."),
    ("Pest", "Eriophyid mite and coreid bug", "Mite damage causes fissures and stunted nuts. Coreid bugs feed on young nuts."),
    ("Disease", "Root (wilt) disease", "Palms with root (wilt) bear fewer and smaller nuts and decline over time. There is no cure; see the disease page."),
]) + """<p>These causes often overlap. A crowded, unirrigated garden with low potash is the classic combination, and fixing only one of the three produces only part of the benefit.</p>"""),
("test", "Test before you treat: soil, leaf and a field check", """
<p>Guessing with boron or potash costs money and can harm palms. Three checks narrow the cause quickly.</p>
""" + steps([
    ("Look at the nut", "Cut open nuts of the right age. Fissures and brown patches mean mite. A dry, thin kernel with no damage points to nutrition or water."),
    ("Look at the palm", "Orange or brown leaf margins with a green midrib triangle point to potassium. Distorted, crinkled new leaves point to boron. See <a href=\"/coconut-nutrient-deficiency-and-yellowing/\">yellowing and deficiencies</a>."),
    ("Test soil and leaf", "ICAR-CPCRI advises testing soil and the 14th frond roughly every three years. Boron below 0.3 ppm in soil or 10 ppm in leaf supports a boron diagnosis."),
    ("Check water and spacing", "Count irrigation gaps in the dry months and measure spacing. Crowded palms compete for water and light.")
]) + """<p>Take leaf samples from the 14th frond as your KVK or soil-testing laboratory instructs. A laboratory can say whether boron, potassium, magnesium or zinc is out of range, so you treat only what is wrong.</p>"""),
("fix", "The fix: what the sources recommend", """
<p>For barren and small nuts, TNAU recommends an extra 2 kg of muriate of potash and 200 g of borax per palm per year for three years, in addition to the normal fertilizer dose. This is a multi-year correction. Do not expect a different bunch next month; the improvement shows in the nuts that develop after the correction.</p>
<p>Other institutions give different borax figures for severe boron problems, from about 50 g per palm per year up to 500 g for severe adult cases in two splits. Because these differ and because borax is toxic when overdone, confirm the dose with your KVK and split it, rather than putting it down once.</p>""" + table(["Action", "What to do", "Source basis"], [
    ["Potash", "Keep the full 1,200 g K<sub>2</sub>O in the baseline; add extra muriate of potash only as TNAU advises for barren nuts", "ICAR-CPCRI and CDB (2020); TNAU"],
    ["Boron", "About 200 g borax per palm per year for small or barren nuts; confirm locally", "TNAU; CPCRI TB-40"],
    ["Organic matter", "50 kg farmyard manure or compost, or 10 to 20 kg vermicompost, per palm per year", "ICAR-CPCRI and CDB (2020)"],
    ["Irrigation", "Regular irrigation, especially through summer filling", "TNAU; CPCRI"],
    ["Moisture conservation", "Husk burial or coir pith compost in the basin", "CPCRI research summary"],
]) + callout("warn", "Do not copy a dose from a video", "Online videos often quote one borax number for every palm. Institutional guidance varies by region, soil and severity. Check locally.")),
("variety", "Variety and age: what is normal", """
<p>Dwarfs generally begin bearing earlier than talls, and hybrids sit between them, and the nut characteristics of each type differ. Young palms in their first bearing years often give smaller, fewer nuts than they will at full maturity; stable yield is reported only after many years. Judge size against what the variety is meant to give, not against a photograph from another region.</p>
<p>If you planted from unselected seed nuts, some palms in the garden may simply be poor genetic types. Mark the best and worst palms. Over several years you will know which ones respond to care and which should be replanted with quality seedlings of a variety recommended for your state.</p>"""),
("prevent", "Prevention: keep nut size from slipping", """
""" + checks([
    "Apply the full NPK dose on time, with potash split across the year.",
    "Irrigate through the dry months and bury husks or apply coir pith.",
    "Test soil and the 14th frond about every three years.",
    "Control mite and rats before nuts are damaged.",
    "Do not overcrowd; check spacing against the <a href=\"/coconut-spacing-and-plants-per-acre/\">spacing guide</a>.",
    "Replace unproductive palms rather than feeding them for years.",
]) ),
]

FAQ = [
    ("Why are my coconuts small and light?", "The most common causes are potassium and boron shortage, drought during nut filling, thick population and pests or disease. Test soil and leaf before you treat."),
    ("How do I increase coconut size?", "Apply the full balanced NPK dose, keep potash adequate, irrigate regularly, conserve moisture and correct boron if it is low. For small or barren nuts TNAU gives extra muriate of potash and borax for three years."),
    ("What is a barren nut in coconut?", "A barren nut is an empty or very thinly filled nut, often linked with potassium and boron shortage."),
    ("How much borax should I give for small nuts?", "TNAU suggests about 200 g per palm per year for barren or small nuts. Other institutions give 50 to 500 g in different cases, so confirm locally."),
    ("Does potash increase nut size?", "Potassium is central to nut filling, and the standard adult dose is 1,200 g K2O per year. Cutting it lowers nut size."),
    ("Can eriophyid mite cause small nuts?", "Yes. Mite damage causes brown patches, fissures and distorted, smaller nuts. See the mite page."),
    ("How long before size improves after treatment?", "Nuts take many months to develop, so improvements show in later bunches. TNAU's correction runs for three years."),
    ("Do hybrids give bigger nuts?", "Hybrids are bred for earlier bearing and higher nut numbers; size depends on the cross and on care. Compare specific varieties on official sites."),
]
PAS = ["coconut nuts small size reason", "barren coconut nuts remedy", "increase coconut size", "coconut fruit not filling", "potash and borax for coconut", "coconut nut size fertilizer",
       "empty coconut shell no water", "coconut tree poor yield", "coconut water less in nuts", "14th frond leaf test coconut"]
RELATED = [("/coconut-button-shedding-and-nut-fall/", "Button shedding and nut fall", "Why young nuts drop."),
           ("/coconut-fertilizer-schedule-and-calculator/", "Fertilizer schedule and calculator", "Doses per palm and per acre."),
           ("/pests-and-diseases/coconut-eriophyid-mite/", "Eriophyid mite", "Nut damage you may mistake for nutrition.")]
SOURCES = ["ICAR-CPCRI and Coconut Development Board (2020). Cultivation Practices for Coconut.",
           "ICAR-CPCRI Technical Bulletin 40. Boron deficiency in coconut: diagnosis and correction.",
           "TNAU Agritech Portal. Coconut nutrient management and special problems.",
           "Malhotra et al. (2017). Diagnosis and management of soil fertility constraints in coconut. Indian Journal of Agricultural Sciences."]
