from article import table, callout, steps, checks, cards

PATH = "/not-flowering/"
KICKER = "Problem guide"
H1 = "Coconut Tree Not Flowering or Not Bearing: Reasons and What to Do"
TITLE = "Coconut Tree Not Flowering or Bearing: Causes and Fixes | CoconutFertilizer.in"
DESC = "Why a mature coconut palm is not flowering: age, variety, shade, intercropping, nutrient shortage, drought and root disease. A step-by-step diagnosis."
HERO = ("A mature coconut palm with a healthy crown but no flower spikes or bunches", "Wide shot of the palm and crown; second shot of the leaf axils where spikes should emerge.")
QUICK = ("First check age and variety: dwarfs usually flower in 3 to 4 years, hybrids in 3 to 5, and talls in 5 to 7. A palm past that age that has not flowered is usually held back by shade, "
         "underplanting or crowding, severe potassium, boron, nitrogen, phosphorus or magnesium shortage, prolonged drought, root (wilt) disease or Ganoderma, or white grubs. "
         "Work through light, water, nutrition and disease in that order before spending money.")

SECTIONS = [
("age", "How long should a coconut palm take to flower?", """
<p>Flowering age depends on the type of palm. Published figures for India give about 3 to 4 years for dwarfs, 3 to 5 years for hybrids, and 5 to 7 years for talls after field planting (Niral, Rajesh and Parthasarathy, ICAR-CPCRI). Another review states that flowering commences at 4 to 6 years depending on variety, with dwarfs earlier than talls, and that it may be delayed for years by management such as underplanting or intercropping.</p>
<p>These are guides, not deadlines. Palms grown from unselected seed vary, soil and rainfall change the pace, and a palm that was transplanted late or planted too deep can lose a year or more. If your palm is within the range for its type, patience and good care are the right response. If it is clearly beyond the range, move on to the diagnosis below.</p>
<p>It also helps to know what a normal flowering palm looks like. In regular bearers, the number of leaves and the number of flower spikes both stay near twelve per year, and a new spike emerges from the base of each new leaf. A palm that is producing leaves but no spikes is not dead; it is holding back.</p>"""),
("reasons", "Why a mature palm is not flowering", """
""" + cards([
    ("Light", "Shade and crowding", "Deep shade or a thick population delays flowering. The review of coconut flowering says underplanting or intercropping can delay it for years."),
    ("Nutrition", "Severe K, B or N shortage", "CDB and CPCRI list severe potassium, boron or nitrogen deficiency among the reasons for non-bearing."),
    ("Nutrition", "Low phosphorus or magnesium", "A Sri Lankan study of bearing and non-bearing palms of identical age found lower magnesium and phosphorus in the non-bearing palms, and linked phosphorus with initial flowering."),
    ("Water", "Prolonged drought", "Long dry spells without irrigation stop spike development and can leave the palm in survival mode."),
    ("Disease", "Root (wilt) or Ganoderma", "These diseases reduce or stop bearing. Root (wilt) has no cure; Ganoderma shows basal bleeding."),
    ("Pest", "White grubs", "Grubs feeding at the roots make leaves yellow, nuts fall early and flowering delayed. Digging at the base exposes the grubs."),
]) + """<p>Notice that most of these have visible signs in the leaves, roots or crown. A non-flowering palm that otherwise looks healthy, with dark green fronds and a full crown, is more often a case of light, age or variety than of deficiency.</p>"""),
("diagnose", "A step-by-step diagnosis", """
""" + steps([
    ("Confirm the variety and age", "Compare with the flowering ages above. Check planting records or ask the nursery."),
    ("Check light", "Is the crown shaded by taller trees or by neighbouring palms? Measure the spacing and look at the shade."),
    ("Look at the crown", "Count the leaves and look for spears and spikes in the leaf axils. Dry, short, yellow or distorted leaves point to deficiency or disease."),
    ("Dig at the base", "Expose the roots on one side. White grubs, rotting roots or very few new roots explain a lot."),
    ("Check water history", "Was there a long dry period or waterlogging in the last year?"),
    ("Test soil and 14th frond", "Ask for N, P, K, Mg and B. ICAR-CPCRI advises testing every three years."),
    ("Rule out disease", "Look for flaccid ribbing leaflets (root wilt), basal bleeding (Ganoderma) or a rotting spindle (bud rot). See the <a href=\"/pests-and-diseases/\">disease clinic</a>."),
]) ),
("fix", "What to do for each cause", "" ),
("replace", "When a palm is not worth saving", """
<p>Some palms never become productive. TNAU's guidance for root (wilt) affected gardens is to remove palms yielding fewer than about ten nuts a year and replant with recommended varieties. For palms that are simply poor genetic types or are severely diseased, the cost of years of fertilizer and water is greater than the return. A planting with a mix of strong and weak palms should be reviewed palm by palm, and weak palms replaced with quality seedlings from a trusted nursery.</p>
<p>If the cause is a young palm that is not yet at flowering age, do not replace it. Give it balanced nutrition, water and light, and review again after another season.</p>"""),
("prevent", "How to avoid delayed flowering in new plantings", """
""" + checks([
    "Plant selected, vigorous seedlings of a variety suited to your region.",
    "Do not plant too deep; keep the bole above ground level.",
    "Follow the recommended spacing so crowns get light.",
    "Irrigate young palms through the first dry seasons.",
    "Apply the age-wise fertilizer doses from the <a href=\"/coconut-fertilizer/\">schedule and calculator</a>.",
    "Choose intercrops that do not shade the young palms.",
]) ),
]
SECTIONS[3] = ("fix", "What to do for each cause", """
""" + table(["Cause found", "What to do", "Basis"], [
    ["Shade or crowding", "Thin or remove competing trees, and avoid shade-making intercrops in young gardens", "Review of coconut flowering biology"],
    ["Potassium, boron or nitrogen shortage", "Apply the balanced NPK dose with full potash and correct boron as recommended locally", "ICAR-CPCRI and CDB (2020); TNAU"],
    ["Phosphorus or magnesium low", "Follow the soil test; 0.5 kg magnesium sulphate per palm per year in September to October is the CPCRI figure for magnesium shortage", "CPCRI research summary; Sri Lankan study"],
    ["Drought", "Irrigate regularly and conserve moisture with husk burial or coir pith", "TNAU; CPCRI"],
    ["White grubs", "Cultural methods and biological options per your KVK", "TNAU"],
    ["Root (wilt) or Ganoderma", "No cure for root wilt; remove poor yielders; isolate Ganoderma with a trench and apply neem cake and Trichoderma", "CDB/CPCRI (2020)"],
]) + callout("tip", "Give it a full cycle", "A coconut palm takes many months from spike initiation to a visible bunch. After you fix a cause, wait through at least one full year before you judge the result."))

FAQ = [
    ("At what age does a coconut tree start flowering?", "Dwarfs flower in about 3 to 4 years, hybrids in 3 to 5, and tall palms in 5 to 7 years after planting, depending on variety and care (ICAR-CPCRI)."),
    ("Why is my coconut tree not giving flowers?", "Common reasons are age or variety, shade, underplanting, severe potassium, boron or nitrogen shortage, drought, root disease and white grubs."),
    ("Can fertilizer make a coconut tree flower?", "Balanced nutrition helps if a shortage is the cause. A Sri Lankan study linked low phosphorus and magnesium with non-bearing palms. Test first."),
    ("Does shade stop coconut from flowering?", "Heavy shade, crowding and underplanting can delay flowering for years."),
    ("Why does my coconut tree only have male flowers?", "A spike carries many male flowers and relatively few female ones, and male flowers open first. A palm shedding all its female flowers is a different issue; see <a href=\"/fruit-dropping/\">fruit dropping</a>; if flowers open but few nuts form, see <a href=\"/fruit-setting/\">fruit setting</a>."),
    ("My coconut palm is 8 years old and has not flowered. What should I do?", "Check the variety, light, roots and nutrition in that order, and test the soil and leaf. Palms beyond the usual range often have a clear cause."),
    ("Is white grub a reason for non-flowering coconut?", "TNAU lists delayed flowering with yellow leaves and premature nut shedding among white grub symptoms; digging at the base exposes them."),
    ("When should I replace a non-bearing palm?", "If it yields very little year after year despite correct care, or is diseased, replace it with a recommended variety."),
]
PAS = ["coconut tree not flowering reason", "coconut tree not giving fruit", "coconut tree flowering age", "dwarf coconut flowering time", "coconut tree only leaves no nuts", "how to make coconut tree flower",
       "coconut palm not bearing after 8 years", "shade coconut yield", "coconut tree phosphorus", "coconut white grub"]
RELATED = [("/fruit-setting/", "Fruit setting problems", "Flowers open but few nuts form."), ("/slow-growth/", "Slow growth and stunted palms", "Why a palm grows slowly and what helps."),
           ("/fruit-dropping/", "Button shedding and nut fall", "When flowers form but nuts drop."),
           ("/coconut-fertilizer/", "Fertilizer schedule and calculator", "Doses by palm age.")]
SOURCES = ["Niral, V., Rajesh, M. K. and Parthasarathy, V. A. Coconut (flowering ages of dwarfs, talls and hybrids). ICAR-CPCRI.",
           "Review of coconut flowering and pollination biology (core.ac.uk/download/236019909).",
           "Sri Lanka Coconut Research Institute study of bearing and non-bearing palms (core.ac.uk/download/52172896).",
           "ICAR-CPCRI and Coconut Development Board (2020). Cultivation Practices for Coconut.",
           "TNAU Agritech Portal. Coconut special problems and pest notes."]
