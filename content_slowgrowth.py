from article import table, callout, steps, checks, cards

PATH = "/slow-growth/"
KICKER = "Problem guide"
H1 = "Slow Growth and Stunted Coconut Palms: Causes and Corrections"
TITLE = "Coconut Slow Growth and Stunted Palms: Causes and Fixes | CoconutFertilizer.in"
DESC = "Coconut palm growing slowly, thin trunk, tapering top or few leaves? Micronutrient disorders, crowding, water, soil and disease explained with sourced corrections."
HERO = ("A stunted young coconut palm beside a vigorous palm of the same age", "Two palms of the same age in the same garden, full height shot with a measuring pole.")
QUICK = ("A coconut palm that grows slowly is usually held back by crowding, missing manure and irrigation, poor soil pH or drainage, micronutrient shortage (boron, zinc, manganese, iron, copper), "
         "white grubs, or root disease. TNAU names thick population, lack of manuring and lack of irrigation as the usual reasons for low performance. Check the roots, soil and leaves, "
         "then correct the cause. A tapering trunk with few leaves (pencil point) needs the micronutrient mixture TNAU describes below, applied along with the normal fertilizer dose.")

SECTIONS = [
("normal", "What is normal growth, and what is slow?", """
<p>A coconut palm is a slow crop by nature. Seedlings spend about a year in the nursery, young palms make a trunk and a growing crown over the first few years, and flowering comes at roughly 3 to 4 years in dwarfs, 3 to 5 in hybrids and 5 to 7 in talls. Stable yield is reported only many years after germination. So the first question is always: slow compared with what?</p>
<p>The fairest comparison is with another palm of the same variety and age in the same garden or the same village. If one block of palms is clearly smaller than the rest, the cause is in that block: soil, drainage, water, shade, or a pest or disease that has taken hold there. If every palm in the garden is behind, think about the whole system: spacing, manuring, irrigation and the quality of the seedlings you planted.</p>
<p>Look at the leaves as well as the trunk. A healthy palm keeps a full, dark green crown of arching fronds and adds a new leaf regularly. A palm that is stuck will have fewer, shorter leaves, a narrowing trunk towards the top, or a crown that looks twisted, stiff or crinkled.</p>"""),
("causes", "Why palms grow slowly", """
""" + cards([
    ("Management", "Thick population, no manure, no water", "TNAU says the low yield in most gardens comes from thick population, lack of manuring and lack of irrigation. The same causes slow growth."),
    ("Micronutrients", "Pencil point (tapering)", "Because of micronutrient deficiency the stem tapers towards its tip with fewer leaves (TNAU). Boron, zinc, manganese, iron, copper and molybdenum are involved."),
    ("Boron", "Crown choking", "Boron shortage can cause distorted, choked new leaves that fail to open properly (CPCRI Technical Bulletin 40)."),
    ("Zinc", "Little leaf", "Zinc shortage gives small, narrow leaflets. The research summary lists zinc sulphate with farmyard manure as the correction."),
    ("Manganese", "Frizzle top", "Manganese shortage gives stiff, frizzled new leaves, corrected with manganese sulphate."),
    ("Roots", "White grubs and root disease", "Grubs chew the roots and make leaves yellow. Root (wilt) disease reduces vigour and has no cure."),
    ("Soil", "pH, salinity, hardpan, waterlogging", "Very acid or alkaline soil, a hard layer under the pit, or standing water in the monsoon all restrict roots."),
    ("Planting", "Poor seedlings or deep planting", "Weak seedlings and burying the collar too deep can leave a palm behind for years."),
]) + """<p>Many of these produce similar symptoms, so diagnose the root and soil before you buy fertilizer.</p>"""),
("pencil", "Pencil point and micronutrient disorders", """
<p>Pencil point is the best-known micronutrient disorder behind slow, tapering growth. TNAU describes a trunk that narrows towards its tip and carries fewer leaves. The institute's correction, applied along with the recommended fertilizer dose, is to dissolve 225 g each of borax, zinc sulphate, manganese sulphate, ferrous sulphate and copper sulphate, plus 10 g of ammonium molybdate, in 10 litres of water and pour it into a basin of 1.8 m radius. TNAU says the disorder can be corrected if noticed early, and that severely affected palms may be removed and replaced with new seedlings.</p>""" + callout("warn", "Safety-sensitive: reviewer approval pending. A strong mixture", "This is a concentrated, multi-nutrient correction from an institute guide. Use it only where the symptoms and a leaf test support it, wear gloves and apply it as the guide says. Do not repeat it more often than recommended.") + """
<p>Individual disorders have single-nutrient corrections in the sources we reviewed. For little leaf, the research summary gives zinc sulphate at about 25 kg per hectare, or 75 g per tree per year, with 10 kg farmyard manure. For frizzle top, manganese sulphate at about 25 kg per hectare. For crown choking, borax, with doses that differ between institutions; see <a href="/small-nuts/">small nuts</a> and confirm locally.</p>
<p>All of these disorders are worse on sandy, alkaline or leached soils and when organic matter is low. That is why every guide returns to manure, mulching and moisture conservation as the foundation.</p>"""),
("diagnose", "A step-by-step diagnosis", """
""" + steps([
    ("Compare with healthy palms", "Measure height or girth of a slow palm and a healthy palm of the same variety and age."),
    ("Check spacing and shade", "Count palms per acre and look for shade from trees. See the <a href=\"/coconut-spacing-and-plants-per-acre/\">spacing guide</a>."),
    ("Check the crown", "Look for narrowing, crinkled, choked or stiff new leaves, and for yellowing."),
    ("Dig at the base", "Expose roots on one side. Look for white grubs, rotten roots or very few new roots."),
    ("Test soil and leaf", "Ask for pH, salinity, N, P, K, Mg and boron. ICAR-CPCRI advises soil and 14th-frond tests about every three years."),
    ("Check drainage", "Dig a pit after rain to see if water stands. Hardpan and waterlogging are common hidden causes."),
    ("Rule out disease", "Flaccid, ribbed leaflets suggest root (wilt). Basal bleeding suggests Ganoderma. See the <a href=\"/pests-and-diseases/\">disease clinic</a>."),
]) ),
("fix", "The corrections that work", """
""" + table(["Cause", "Correction", "Basis"], [
    ["Thick population or shade", "Thin the garden to recommended spacing; remove competing trees", "TNAU"],
    ["No manure", "50 kg farmyard manure or compost, or 10 to 20 kg vermicompost, per palm per year", "ICAR-CPCRI and CDB (2020)"],
    ["Low NPK", "Balanced dose by age with full potash; use the <a href=\"/coconut-fertilizer/\">calculator</a>", "ICAR-CPCRI and CDB (2020)"],
    ["No irrigation", "Regular irrigation and husk burial or coir pith", "TNAU; CPCRI"],
    ["Pencil point", "TNAU multi-nutrient mixture with the normal dose; remove severe palms", "TNAU"],
    ["Acid soil (pH below 5.5)", "Lime", "TNAU"],
    ["Alkaline soil (pH above 8.0)", "Gypsum", "TNAU"],
    ["White grubs", "Cultural and biological control per your KVK", "TNAU"],
    ["Root (wilt)", "No cure; replant poor yielders with recommended varieties", "CDB/CPCRI (2020)"],
]) ),
("young", "Special care for young palms", """
<p>The first three years decide the palm's future. Plant good seedlings at the recommended spacing with the collar above ground, keep the pit free of weeds, and water through every dry season. A young palm that is waterlogged in the monsoon or dry in summer can lose a year of growth. Keep young palms out of heavy shade from intercrops, and give them the age-wise fertilizer in the calculator rather than the adult dose.</p>
<p>Protect against rhinoceros beetle early, because it attacks the crown of young palms. The research summary gives 250 g neem cake mixed with 250 g sand in the leaf axils in May, September and December.</p>"""),
("when", "When to replace a palm", """
<p>If a palm stays stunted after two seasons of correct care, and tests show no fixable cause, it is usually cheaper to replace it than to feed it for years. Replace with healthy seedlings of a variety recommended for your state, and keep records of what you tried, because that diary teaches you more than any guide.</p>"""),
]
FAQ = [
    ("Why is my coconut tree not growing?", "Check spacing and shade first, then water, manure, soil pH and drainage, then roots for grubs or disease. TNAU names thick population and lack of manuring and irrigation as the main reasons for poor performance."),
    ("What is pencil point disorder in coconut?", "A micronutrient deficiency where the trunk tapers toward the tip and carries fewer leaves (TNAU)."),
    ("How do I correct pencil point in coconut?", "TNAU describes 225 g each of borax, zinc, manganese, iron and copper sulphate plus 10 g ammonium molybdate in 10 litres of water, poured in a 1.8 m radius basin with the normal fertilizer dose."),
    ("Why are my coconut leaves small and narrow?", "Narrow, small leaflets point to zinc shortage (little leaf), corrected with zinc sulphate and farmyard manure per the research summary."),
    ("Does too little water stop coconut growth?", "Yes. Lack of irrigation is one of the main reasons for poor performance, and summer water stress slows young palms."),
    ("How long should a coconut palm take to grow?", "Dwarfs flower in about 3 to 4 years, hybrids in 3 to 5 and talls in 5 to 7, with stable yield only years later."),
    ("Can root wilt cause stunted growth?", "Root (wilt) disease reduces vigour and yield and has no cure. Look for flaccid, ribbed leaflets."),
    ("Should I replace a stunted coconut palm?", "If it stays stunted after two seasons of correct care and tests, replacement with a recommended variety is usually cheaper than years of feeding."),
]
PAS = ["coconut tree not growing properly", "coconut tree growth slow reason", "stunted coconut tree", "pencil point disease coconut", "little leaf coconut zinc", "coconut crown choking boron",
       "how to make coconut grow faster", "coconut sapling not growing", "coconut tree thin trunk", "micronutrient mixture for coconut"]
RELATED = [("/yellow-leaves/", "Yellow leaves and deficiencies", "Read leaf colour patterns."),
           ("/not-flowering/", "Coconut tree not flowering", "When a mature palm will not flower."),
           ("/coconut-fertilizer/", "Coconut fertilizer", "Doses by age with a calculator.")]
SOURCES = ["TNAU Agritech Portal. Coconut: special problems (pencil point, button shedding, low yield) and nutrient management.",
           "ICAR-CPCRI Technical Bulletin 40. Boron deficiency in coconut: diagnosis and correction.",
           "ICAR-CPCRI and Coconut Development Board (2020). Cultivation Practices for Coconut.",
           "Malhotra et al. (2017). Diagnosis and management of soil fertility constraints in coconut. Indian Journal of Agricultural Sciences."]
