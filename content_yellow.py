from article import table, callout, steps, checks, cards

PATH = "/yellow-leaves/"
KICKER = "Problem guide"
H1 = "Yellow Leaves on Coconut Trees: Nutrient Deficiency, Disease or Water Stress?"
TITLE = "Coconut Tree Yellow Leaves: Causes and Remedies | CoconutFertilizer.in"
DESC = "Yellowing coconut leaves explained: nitrogen, potassium, magnesium, iron, sulphur and boron symptoms, plus root wilt, Ganoderma, drought and whitefly look-alikes."
HERO = ("Coconut crown showing yellowing on the oldest fronds beside a healthy green crown", "Wide crown shot plus close-ups of a leaflet with an orange margin and green midrib triangle.")
QUICK = ("Which leaves yellow tells you the cause. Oldest leaves turning evenly yellow point to nitrogen. Orange-brown margins with a green triangle at the midrib point to potassium. "
         "A yellow band with a green centre points to magnesium. Youngest leaves yellowing points to iron or sulphur. Flaccid, ribbed leaflets and basal bleeding are diseases, not shortages. "
         "Confirm with a soil and 14th-frond leaf test before you buy inputs.")

SECTIONS = [
("first", "Start with where the yellowing is", """
<p>Plant nutrients behave in two ways. Mobile nutrients, such as nitrogen, potassium and magnesium, are moved by the palm from old leaves to new ones when supply is short, so the oldest leaves show symptoms first. Immobile nutrients, such as iron and sulphur in the sources we reviewed, cannot be moved, so the youngest leaves show them first. Diseases and water stress follow other patterns. Always begin by asking: which leaves, and what shape?</p>
<p>Stand back and look at the whole crown, then walk up to a fallen frond. Note whether the yellow is uniform across the leaflet or concentrated at the margin, tip or midrib, and whether the leaf is firm or limp. Photograph it. The same photograph helps your KVK and helps you compare next season.</p>"""),
("key", "Symptom key: nutrient deficiencies", """
""" + table(["What you see", "Likely cause", "Correction in the sources"], [
    ["Uniform yellowing of the oldest leaves", "Nitrogen", "500 g N per palm per year plus 50 kg farmyard manure (ICAR-CPCRI and CDB, 2020)"],
    ["Orange margin with a green triangle at the midrib; tips may dry", "Potassium", "1,200 g K<sub>2</sub>O per palm per year in splits"],
    ["Yellow band with a green centre on older leaves", "Magnesium", "0.5 kg magnesium sulphate per palm per year in September to October (CPCRI)"],
    ["Yellowing of the youngest leaves", "Iron or sulphur", "0.25 to 0.5 kg ferrous sulphate; 2 to 5 kg gypsum for sulphur (research summary)"],
    ["Narrow, tapering new growth, choked crown", "Boron or several micronutrients", "See <a href=\"/slow-growth/\">slow growth</a>; confirm doses locally"],
]) + callout("note", "Dose figures", "Doses are what the cited institutions recommend for adult palms. Check the exact figure for your soil and state with your KVK, and use the <a href=\"/coconut-fertilizer/\">calculator</a> for NPK.")),
("lookalikes", "Not every yellow leaf is a deficiency", """
""" + cards([
    ("Disease", "Root (wilt)", "Leaflets turn flaccid and ribbed, then yellow, in endemic regions. It has no cure; a leaf test will not fix it."),
    ("Disease", "Ganoderma basal stem rot", "Yellowing with drooping fronds and bleeding at the base of the trunk. Isolate with a trench and treat per official guidance."),
    ("Water", "Drought or waterlogging", "Fronds droop and yellow without a pattern; check soil moisture and drainage."),
    ("Pest", "White grubs", "Yellow leaves with early nut shedding and delayed flowering; exposed grubs when you dig at the base."),
    ("Pest", "Whitefly", "White spirals underneath and black sticky mould above, which look dark, not yellow. See <a href=\"/whitefly/\">whitefly</a>."),
    ("Disease", "Leaf blight", "Lesions with an inverted V shape that dry from the tip, not an even colour change."),
]) ),
("test", "Confirm with a test", """
<p>A colour guide narrows the possibilities, but a test settles the matter. ICAR-CPCRI advises testing the soil and the 14th frond roughly every three years. Take the sample the way your laboratory instructs, because wrong sampling gives wrong advice. Ask for pH, salinity and N, P, K, Mg, boron and other micronutrients. Ask the laboratory how to read your phosphorus result for your soil type and test method; threshold figures quoted online have not been verified for every soil.</p>
<p>When disease is likely, send photographs and, if asked, a sample to your KVK or the CPCRI station rather than a soil lab.</p>"""),
("fix", "What to do, in order", """
""" + steps([
    ("Identify the pattern", "Note which leaves and what shape using the key above."),
    ("Rule out disease and pests", "Check the base, roots and underside of leaves."),
    ("Fix water and drainage", "Irrigate through dry months and open drains before rains."),
    ("Apply the balanced dose", "Use the age-wise NPK doses and 50 kg organic manure per adult palm."),
    ("Correct the specific shortage", "Magnesium sulphate, ferrous sulphate or gypsum as the table says, confirmed by test."),
    ("Mulch and conserve moisture", "Husk burial or coir pith keeps nutrients available."),
    ("Review in six months", "New leaves should come out greener. Old yellow leaves will not recover; judge by new growth."),
]) + callout("tip", "Old leaves do not turn green again", "A leaf that has yellowed will stay yellow. The proof of a correct fix is healthy new fronds over the next months, not a change in old ones.") ),
("mistakes", "Common mistakes", """
<p>The most common mistake is applying nitrogen to every yellow palm. Orange margins on older leaves are potassium, and extra urea makes it worse. The second mistake is spraying a leaf feed on a palm whose roots are rotten or whose soil is waterlogged. The third is skipping the organic manure, which holds water and nutrients in the root zone and reduces the shortages in the first place. The fourth is copying a dose from a different crop or region.</p>"""),
]
FAQ = [
    ("Why are my coconut leaves turning yellow?", "Check which leaves are affected. Oldest leaves yellow evenly means nitrogen, orange margins with a green midrib triangle means potassium, a yellow band with a green centre means magnesium, and young leaves yellow means iron or sulphur. Diseases and water stress look different."),
    ("What fertilizer is best for yellow coconut leaves?", "It depends on the cause. A balanced NPK dose with full potash and 50 kg organic manure is the foundation, with magnesium, iron or gypsum added only when indicated."),
    ("How do I treat potassium deficiency in coconut?", "Apply 1,200 g K2O per adult palm per year in splits, as ICAR-CPCRI and CDB recommend. Orange margins with a green triangle are the sign."),
    ("How much magnesium sulphate for coconut?", "The CPCRI figure is 0.5 kg per palm per year in September to October for older-leaf marginal yellowing."),
    ("Is yellowing a sign of root wilt?", "It can be. Root (wilt) shows flaccid, ribbed leaflets and then yellowing, with no cure. A test will not show a deficiency in that case."),
    ("Can too much water make coconut leaves yellow?", "Yes. Waterlogging and drought both cause general yellowing and drooping."),
    ("Will yellow leaves turn green again after fertilizer?", "No. Judge success by the colour of new leaves."),
    ("How often should I test coconut soil and leaves?", "ICAR-CPCRI advises testing soil and the 14th frond about every three years."),
]
PAS = ["coconut tree leaves turning yellow", "coconut yellow leaves treatment", "coconut leaf yellowing and drying", "potassium deficiency coconut", "magnesium deficiency coconut palm",
       "coconut tree yellow fronds fertilizer", "coconut tip drying", "nitrogen deficiency coconut", "coconut leaf color chart", "14th frond sampling coconut"]
RELATED = [("/coconut-fertilizer/", "Coconut fertilizer", "Doses and calculator."),
           ("/slow-growth/", "Slow growth", "Pencil point and micronutrient disorders."),
           ("/root-wilt/", "Root (wilt) disease", "When yellowing is a disease.")]
SOURCES = ["ICAR-CPCRI and Coconut Development Board (2020). Cultivation Practices for Coconut.",
           "Malhotra et al. (2017). Diagnosis and management of soil fertility constraints in coconut. Indian Journal of Agricultural Sciences.",
           "TNAU Agritech Portal. Coconut nutrient management and special problems.",
           "KAU Package of Practices: Crops (2011)."]
