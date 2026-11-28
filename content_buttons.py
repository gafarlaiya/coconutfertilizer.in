from article import table, callout, steps, checks, cards

PATH = "/fruit-setting/"
KICKER = "Problem guide"
H1 = "Coconut Fruit Setting Problems: Button Shedding, Flowers Falling and Nut Drop"
TITLE = "Coconut Fruit Setting Problem: Flowers and Nuts Falling | CoconutFertilizer.in"
DESC = "Coconut flowers but no fruit set, buttons and young nuts falling? Causes: normal shedding, water stress, potassium and boron shortage, pests and Mahali. A diagnostic key and an evidence-based fix plan."
HERO = ("A coconut spadix with young green buttons and some fallen buttons on the ground", "Bunch with buttons at several sizes; second shot of fallen buttons cut open to check for pest or rot.")
QUICK = ("Poor fruit setting in coconut means the flowers open but few turn into nuts: buttons, flowers or young nuts fall. Some button shedding is normal: course notes report that only about 2 to 40 per cent of female flowers reach maturity. It becomes a problem when most buttons and small nuts fall. "
         "The usual causes are summer water stress, potassium and boron shortage, poor pollination, soil that is too acid or too alkaline, and pests or Mahali. "
         "Open a few fallen buttons, note their size and what the cut surface looks like, then match them to the key below before spending on inputs.")

SECTIONS = [
("normal", "Is button shedding normal?", """
<p>Yes, to a degree. A coconut palm in regular bearing produces roughly one flower spike, called a spadix, from the base of each new leaf, about twelve a year. Each spadix carries thousands of male flowers and only a few hundred female flowers at the base. The female flowers are the buttons. Published botany notes say that generally not more than 2 to 40 per cent of the female flowers reach maturity under normal conditions (eAgri course notes, ICAR/State Agriculture Universities).</p>
<p>So a garden that sheds many buttons is not automatically sick. The palm sets more flowers than it can carry, and it lets the weakest go. The question to ask is whether this year is worse than usual for your palms, and whether the fall extends to larger nuts, where it is no longer routine.</p>
<p>There is a timing rule that helps. Female flowers become receptive around 19 to 20 days after the spathe opens. Pollen must reach them in that window. In tall palms the male phase finishes before the female phase begins within one spadix, so pollen has to come from another spadix or another palm, carried by wind and insects. Dwarf palms are more often self-pollinating. This is why a garden with weak insect activity, a long rainy spell during flowering, or very few palms nearby can lose more buttons than expected.</p>"""),
("setting", "Fruit setting problem: the same issue in farmers' words", """
<p>Farmers describe this problem in many ways, and all of them usually lead here. <b>Coconut fruit setting problem</b>, <b>flowers falling without fruit</b>, <b>nuts not forming</b>, <b>coconut tree flowers but no fruit</b>, <b>small nuts dropping</b>, <b>tender nuts falling</b>, <b>bunch with only a few nuts</b>: in each case the palm has flowered, but the female flowers (buttons) or young nuts have not been retained. That is fruit setting failure, and the causes and fixes on this page apply.</p>
<p>The test is simple. If the palm never produces flower spikes, go to <a href="/not-flowering/">coconut tree not flowering</a>. If spikes appear and open, but the bunch carries few or no nuts, stay here. If nuts form but stay small or empty, see <a href="/small-nuts/">small nuts</a>.</p>"""),
("causes", "The main causes of button shedding and immature nut fall", """
<p>Sources agree that there is no single cause. The list below is ordered roughly from the most common to the least, but your own diagnosis matters more than any ranking.</p>
""" + cards([
    ("Water", "Moisture stress, then sudden rain", "Summer drought stresses the palm, and shedding rises when heavy rain follows a dry spell. TNAU advises regular irrigation to reduce button fall."),
    ("Nutrition", "Potassium, boron and zinc shortage; too much nitrogen", "CPCRI links boron deficiency with button shedding, and the research summary lists K, B and Zn shortage and excess N as the nutrient causes."),
    ("Soil", "Acid or alkaline soil", "TNAU states that soil pH below 5.5 (too acid) or above 8.0 (too alkaline) can cause button shedding. Lime corrects acidity and gypsum helps alkalinity."),
    ("Pollination", "Poor pollen transfer", "Weak wind or insect activity, rain during the receptive window, or genetic nature of the variety can leave flowers unfertilised."),
    ("Pests", "Mites, bugs, rats, grubs", "The eriophyid mite lives under the bracts of fertilised female flowers. White grubs at the roots can cause premature nut shedding and yellow leaves."),
    ("Disease", "Mahali (Phytophthora palmivora)", "Shedding of female flowers and young nuts is the common symptom. Drainage and spacing matter."),
]) + """
<p>Notice how many of these are fixed by good basics. Water, balanced fertilizer, a healthy soil pH and clean crowns solve most of the common cases without any specialist product.</p>"""),
("diagnose", "How to diagnose your palm: the dissection test", """
<p>A farmer's best tool is a knife. Collect ten or twenty fallen buttons from under a few affected palms. Sort them by size and cut them open.</p>
""" + table(["What you find", "What it points to", "What to check next"], [
    ["Tiny buttons, clean, dry and shrivelled, no damage", "Normal shedding, pollination failure or moisture stress", "Check irrigation history and recent weather during flowering."],
    ["Larger buttons or small nuts, clean drop, no rot", "Potassium or boron shortage, or water stress", "Check leaf colour pattern, last fertilizer date, soil and leaf tests."],
    ["Brown patches or fissures starting under the perianth", "Eriophyid mite", "See <a href=\"/eriophyid-mite/\">eriophyid mite</a> and inspect the bunch."],
    ["Rotting at the base, wet, foul smell, rubbery stalk", "Mahali (Phytophthora) or fungal rot", "Check drainage, rain, spacing and the crown. Ask an expert."],
    ["Gnaw marks or tooth marks on nuts", "Rats", "Look for gnawed husks on the ground and in the crown."],
    ["Pinkish wax colonies on buttons", "Mealybugs", "Inspect the spindle and spathes; ants usually accompany them."],
]) + callout("tip", "Write it down", "Note the date, rainfall, last irrigation and last fertilizer next to what you found. A small diary turns a mystery into a pattern within two seasons.")),
("nutrition", "Nutrition fixes: potash, boron and balanced NPK", """
<p>Start with the fertilizer baseline. An adult tall palm needs about 500 g nitrogen, 320 g P<sub>2</sub>O<sub>5</sub> and 1,200 g K<sub>2</sub>O per year in two or more splits (ICAR-CPCRI and CDB, 2020). Potash is the nutrient most closely tied to nut retention and size, so cutting potash to save money is a false economy. Use the <a href="/coconut-fertilizer/">fertilizer calculator</a> to turn these figures into kilograms of urea, super phosphate and muriate of potash.</p>
<p><b>Boron.</b> CPCRI's technical bulletin on boron links deficiency with malformed leaves, aborted flower spikes and button shedding. The doses in institutional guides are not identical. TNAU's special-problems page and research summary give about 200 to 250 g borax per palm per year for button shedding. Other institutional figures for severe boron deficiency range from 50 g to 500 g, in different splits. Because the range is wide and borax is toxic when overdone, we do not give a single number here. Check your leaf test or ask your KVK, then apply in the basin and water in.</p>
<p><b>Pencil-point mixture.</b> For severe micronutrient disorders, TNAU describes dissolving 225 g each of borax, zinc sulphate, manganese sulphate, ferrous sulphate and copper sulphate, plus 10 g of ammonium molybdate, in 10 litres of water and pouring it in a basin of 1.8 m radius, along with the normal fertilizer dose.</p>""" + callout("warn", "Source-specific doses, reviewer approval pending", "Boron has a narrow safe range. Overdosing burns roots and leaves. Never exceed the dose your local institution gives, and do not combine it with random shop mixes.") + """
<p>For barren or small nuts, TNAU also suggests an extra 2 kg of muriate of potash and 200 g of borax per palm per year for three years. See <a href="/small-nuts/">small nuts</a>.</p>"""),
("water", "Water and soil fixes that stop the drop", """
<p>Irrigation is the cheapest button-shedding treatment when summer water is short. Keep soil moisture steady through the dry months and avoid long gaps followed by flooding. Where drip is used, the CPCRI summary gives 27 to 32 litres per palm per day for adults, rising in hot months; follow your local recommendation.</p>
<p>Husk burial conserves monsoon moisture. The research summary describes burying 100 to 300 husks per palm in trenches, concave side up, or applying coir pith compost. Both hold water in the root zone into summer.</p>
<p>Test the soil. If pH is below 5.5, apply lime, and if above 8.0, use gypsum, as TNAU advises. Poor drainage also invites Mahali, so open drains before the monsoon.</p>"""),
("plan", "A practical fix plan, step by step", "" ),
("pests", "Pests and disease that mimic nutrient problems", """
<p>Do not assume a nutrient cause before you have looked at the nut and crown. The eriophyid mite hides under the perianth of fertilised flowers, so it is easy to miss unless you peel back the bracts. White grubs weaken roots, so leaves yellow, nuts fall early and flowering may be delayed. Mahali is favoured by rain and poor drainage. Rats gnaw nuts. Each has its own management in the clinic pages, and each is wasted effort if you apply fertilizer instead.</p>
<p>For the mite, the research sources recommend good irrigation, neem-based and biological options and, where registered, products used as per the current label. Older leaflets mention chemicals that have been banned or cancelled, so check the current registration.</p>"""),
("when", "When to worry and when to wait", """
<p>If shedding eases when rains return or irrigation is fixed, and palms put on healthy new spadices, you probably had a weather-driven spell. If it continues for several months, if larger nuts fall, or if the crown and leaves also look wrong, take action and get expert advice. A palm that sheds heavily year after year needs a systematic check of soil, leaf nutrients and pests, not another round of random sprays.</p>"""),
]
SECTIONS[4] = ("plan", "A practical fix plan, step by step", """
""" + steps([
    ("Dissect fallen buttons", "Use the table above to sort them into clean drop, pest damage and rot."),
    ("Fix water first", "Restore regular irrigation and conserve moisture with husk burial or coir pith compost."),
    ("Check soil pH", "Lime if below 5.5, gypsum if above 8.0, as TNAU advises."),
    ("Apply the balanced NPK dose in splits", "Do not skip potash. Use the calculator for your palm age."),
    ("Add boron only as recommended", "Use the dose your KVK or the cited institute gives, and mix it into the basin soil."),
    ("Clean the crown and control pests", "Remove dried spathes and check for mite, mealybug and rats."),
    ("Improve drainage", "Open drains in waterlogged corners before the monsoon to reduce Mahali risk."),
    ("Record and review", "Note what you did and count nuts per bunch at the next flowering cycle."),
]))

FAQ = [
    ("Why does my coconut tree flower but not set fruit?", "The palm may be flowering normally but losing female flowers to pollination failure, water stress, potassium or boron shortage, poor soil pH, mites or Mahali. Normally only about 2 to 40 per cent of female flowers reach maturity."),
    ("How can I improve fruit setting in coconut?", "Irrigate regularly, apply the balanced NPK dose with full potash, correct soil pH, add boron only as recommended locally, and control mite and rats. There is no single spray that fixes setting."),
    ("Why are my coconut flowers drying and falling?", "Dry or falling flowers and buttons are usually moisture stress, nutrient shortage, failed pollination or pests. Dissect fallen buttons to find which."),
    ("Why are my coconut buttons falling off?", "Common causes are moisture stress, shortage of potassium or boron, soil pH that is too acid or alkaline, poor pollination and pests such as the eriophyid mite. Dissect fallen buttons to narrow it down (TNAU; CPCRI)."),
    ("How many buttons fall naturally?", "Generally not more than 2 to 40 per cent of female flowers reach maturity under normal conditions, so a high fall rate can still be within the normal range (eAgri course notes)."),
    ("Does borax stop button shedding in coconut?", "Boron deficiency is linked with button shedding, and TNAU recommends about 200 to 250 g borax per palm per year for it. Institutional doses vary and an overdose is harmful, so confirm the dose locally."),
    ("Why do young coconuts fall off the tree?", "Nuts that fall at small to medium size are often a sign of potassium or boron shortage, drought followed by heavy rain, Mahali, or pests (research summary of TNAU and CPCRI)."),
    ("Can too much nitrogen cause nut drop?", "The research summary lists excess nitrogen with K, B and Zn shortage as a nutrient cause. Keep fertilizer balanced, with enough potash."),
    ("Is button shedding caused by lack of pollination?", "It can be. Female flowers are receptive around 19 to 20 days after the spathe opens. Weak insect activity, wind or rain at that time can leave flowers unfertilised."),
    ("What is the best fertilizer to stop button shedding?", "There is no single product. Apply the balanced NPK dose with full potash, correct pH, irrigate regularly and add boron as recommended locally."),
    ("Does whitefly cause button shedding?", "Not directly, but a heavy whitefly attack weakens the palm. See <a href=\"/whitefly/\">whitefly on coconut</a>."),
]
PAS = ["coconut fruit setting problem", "coconut flowers falling without fruit", "coconut tree flowers but no fruit", "how to increase fruit set in coconut", "coconut button shedding remedy", "coconut nut fall causes", "coconut tender nuts falling", "borax for coconut tree", "coconut flowers falling", "why coconuts fall before maturity",
       "coconut tree buttons drying", "potash for coconut", "Mahali disease coconut", "coconut fruit setting problems"]
RELATED = [("/small-nuts/", "Small nuts and poor nut size", "Why nuts stay small and how to improve size."),
           ("/coconut-fertilizer/", "Fertilizer schedule and calculator", "Doses per palm and per acre from institutional sources."),
           ("/whitefly/", "Whitefly on coconut", "Identify it and manage sooty mould.")]
SOURCES = ["ICAR-CPCRI and Coconut Development Board (2020). Cultivation Practices for Coconut.",
           "ICAR-CPCRI Technical Bulletin 40. Boron deficiency in coconut: diagnosis and correction (cpcri.gov.in).",
           "TNAU Agritech Portal. Coconut nutrient management and special problems (agritech.tnau.ac.in).",
           "eAgri course notes, HORT282, Lecture 14: Coconut (flowering, pollination and button fall).",
           "TNAU Agritech Portal. Coconut pest and disease management; Mahali (Phytophthora palmivora) notes."]
