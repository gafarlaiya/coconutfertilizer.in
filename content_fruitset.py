from article import table, callout, steps, checks, cards

PATH = "/fruit-setting/"
KICKER = "Problem guide"
H1 = "Coconut Fruit Setting Problems: Flowers Open but Few Nuts Form"
TITLE = "Coconut Fruit Setting Problem: Flowers but No Nuts | CoconutFertilizer.in"
DESC = "Coconut tree flowers but sets few or no nuts? How coconut flowers and pollination work, why female flowers fail, and what you can check in your garden."
HERO = ("A coconut spadix in the male phase with open male flowers and unopened female buttons at the base", "Close shots of a spadix: male flowers along the spikelets, female buttons at the base; one shot of a bunch with a few set nuts.")
QUICK = ("Fruit setting is the step where a female flower is pollinated and becomes a nut. Coconut sets few: published notes say only about 2 to 40 per cent of female flowers reach maturity even in normal conditions. "
         "Failure comes from poor pollination, defective flowers, nutrient shortage (boron and potassium), water stress, the variety, pests such as the eriophyid mite, or bad weather at flowering. "
         "If buttons form and then fall, read the fruit dropping guide. If no flowers appear at all, read not flowering.")

SECTIONS = [
("scope", "Which problem do you have?", """
<p>Farmers describe three different problems with similar words. This page is for the second one.</p>
""" + table(["What you see", "Problem", "Go to"], [
    ["No flower spikes at all on a mature palm", "Not flowering", "<a href=\"/not-flowering/\">Coconut tree not flowering</a>"],
    ["Spikes open, flowers appear, few or no nuts form", "Fruit setting failure (this page)", "Stay here"],
    ["Buttons or young nuts form and then fall", "Fruit dropping", "<a href=\"/fruit-dropping/\">Fruit dropping and button shedding</a>"],
    ["Nuts stay on but are small, light or empty", "Small or barren nuts", "<a href=\"/small-nuts/\">Small nuts</a>"],
])),
("flower", "How a coconut flower spike works", """
<p>The coconut palm is monoecious: one palm carries both male and female flowers, on the same flower spike, called a spadix. A palm in regular bearing produces a spadix from the axil of each new leaf, which works out to about twelve a year. Each spadix has many branches called spikelets. Male flowers sit towards the tip of each spikelet and female flowers towards the base. CPCRI's hybridization bulletin counts about 250 to 300 male flowers on a spikelet and roughly 8,000 to 10,000 male flowers on a whole spadix, against comparatively few female flowers.</p>
<p>Male flowers open first and shed their pollen. Female flowers, the buttons at the base, become receptive later. Course notes put the receptive period at around 19 to 20 days after the spathe opens. In talls there is a clear gap between the male and the female phase of one spadix, so pollen has to come from another spadix, which may be on the same palm or a neighbouring palm. This makes cross-pollination the usual route. Dwarf palms are reported to be mostly self-pollinating, and the two types differ in how much they depend on pollen from outside.</p>
<p>The practical lesson is simple. A palm sheds pollen for weeks, but a female flower is receptive for a short window. A good fruit set needs viable pollen to reach that flower in that window, and it needs the flower and the palm to be healthy enough to carry the nut afterwards.</p>"""),
("normal", "How many flowers should set?", """
<p>Fewer than farmers expect. Published course notes state that generally not more than 2 to 40 per cent of female flowers reach maturity under normal conditions. The same notes list the causes of loss: lack of pollination and fertilization, defects in the flowers, physiological disorders, the genetic nature of the variety, pests and disease, and unfavourable environment. These are course notes, not a controlled trial, so treat the figures as a rough guide.</p>
<p>That range is wide because the palm, the variety and the season all matter. A garden at the low end of the range is not automatically failing. What matters is whether your palms are doing worse than similar palms nearby, or worse than in earlier years.</p>"""),
("causes", "Why female flowers fail to set", """
""" + cards([
    ("Pollination", "Pollen does not reach the flower", "Weak wind or insect activity, or very few palms flowering nearby, can leave receptive flowers unpollinated. Tall palms depend more on pollen from other spadices than dwarfs do."),
    ("Weather", "Rain, heat or dry wind at flowering", "A long wet spell during the receptive window is a plausible cause because it can wash pollen away, though we found no coconut trial that measures it. Hot, dry wind and drought also stress the palm."),
    ("Nutrition", "Boron and potassium shortage", "CPCRI links boron deficiency with malformed and aborted flower spikes and with poor fruiting, since boron is involved in pollen tube growth and flower and fruit development. Potassium supports the retention of nuts."),
    ("Water", "Moisture stress before and during flowering", "A palm short of water sets and holds fewer nuts. Regular irrigation is the standard advice."),
    ("Flower defects", "Genetic or physiological defects", "Some flowers are defective, and some varieties set lower. A rare abnormal form called spicata carries very few male flowers."),
    ("Pests", "Mite, bugs and rats", "The eriophyid mite lives under the bracts of fertilised female flowers and can cause buttons to brown and fall. Rats also gnaw flowers and nuts."),
]) + """<p>Several of these act together. A drought-stressed palm that is also short of boron and potassium is more likely to set poorly, whatever the pollination.</p>"""),
("check", "What to check in your garden", """
""" + steps([
    ("Watch a spadix through its phases", "Mark one spathe when it opens. Note when male flowers shed pollen and when the buttons swell. This tells you whether your palms follow the normal sequence."),
    ("Count what sets", "At a later visit count buttons and set nuts on a few bunches. Compare palms and compare years."),
    ("Check the neighbourhood", "Are many palms flowering at the same time near you? Is there insect activity around the spadix in the morning?"),
    ("Look at the palm", "Distorted new leaves or aborted spikes point to boron. Orange margins on older leaves point to potassium. See <a href=\"/yellow-leaves/\">yellow leaves</a>."),
    ("Review water", "Count dry gaps in the last six months."),
    ("Inspect buttons under the bracts", "Look for mite damage or rat marks."),
    ("Test soil and leaf", "Ask for boron and potassium. A test is better than guessing a dose."),
]) ),
("fix", "What helps, according to the sources", """
<p>No single spray or tonic fixes fruit setting. The sources point to good basics, which also help every other problem on this site.</p>
""" + checks([
    "Irrigate through the dry months and conserve moisture with husk burial or coir pith (CPCRI; KAU).",
    "Apply the balanced NPK dose with the full potash share, using the <a href=\"/coconut-fertilizer/\">fertilizer calculator</a>.",
    "Correct boron only after a leaf or soil test, and only at the dose your institution gives for your soil. Boron has a narrow safe range.",
    "Keep soil pH in a healthy range; TNAU names pH below 5.5 and above 8.0 as problems for button retention.",
    "Control mite and rats in the crown.",
    "Thin crowded gardens so crowns get light and air.",
    "Choose varieties suited to your region when you replant.",
]) + callout("note", "What we could not verify", "Some websites and AI answers advise hormone sprays, bee hives or special flower tonics for coconut. We found no verified institutional trial for these in coconut, so we do not recommend them. If someone sells you one, ask for a coconut trial from your region.") ),
("variety", "Variety, age and seasons", """
<p>A young palm in its first bearing years often sets poorly and gradually improves. Varieties differ in flower number and in how much of it sets. Seasons differ too, and one poor season does not mean something is wrong with the garden. Look for a pattern over two or three years before you act on a single bunch.</p>
<p>Breeders do controlled pollination in coconut and select pollen with at least 50 per cent germination, according to the CPCRI hybridization bulletin. That is research work, not something to attempt in a farm garden, but it shows how much viable pollen matters.</p>"""),
("when", "When to ask for help", """
<p>Ask your Krishi Vigyan Kendra or a CPCRI centre if palms that used to set well now set poorly, if flower spikes are deformed or dry before opening, or if you suspect mite or a disease. Take photographs of the spadix, the buttons and the crown before you call.</p>"""),
]

FAQ = [
    ("Why does my coconut tree flower but not set fruit?", "Common reasons are poor pollination, boron or potassium shortage, moisture stress, mite damage, defective flowers or the variety. Only about 2 to 40 per cent of female flowers normally reach maturity."),
    ("How can I improve fruit setting in coconut?", "Irrigate regularly, apply the balanced NPK dose with full potash, correct boron after a test, keep soil pH healthy and control mite and rats. No single spray is proven."),
    ("What percentage of coconut flowers become nuts?", "Course notes say generally not more than 2 to 40 per cent of female flowers reach maturity under normal conditions."),
    ("Is coconut self-pollinated or cross-pollinated?", "Tall palms are mainly cross-pollinated because the male phase ends before the female phase of the same spadix. Dwarfs are reported to be mostly self-pollinating (CPCRI; course notes)."),
    ("When are coconut female flowers receptive?", "Around 19 to 20 days after the spathe opens, according to course notes, after the male flowers of that spadix have shed pollen."),
    ("Does boron help coconut fruit set?", "CPCRI links boron deficiency with aborted flower spikes and poor fruiting. Doses differ between institutions and boron is harmful in excess, so test first and follow local advice."),
    ("Do bees increase coconut yield?", "Insects visit coconut flowers, but we found no verified trial showing that bee hives raise coconut yield, so we cannot recommend them."),
    ("Why do coconut flowers fall without making nuts?", "If buttons form and drop, see the fruit dropping guide. If the flowers dry on the spadix, check water, boron, mite and the weather during flowering."),
]
PAS = ["coconut fruit setting problem", "coconut tree flowers but no fruit", "coconut flowers falling without fruit", "how to increase fruit set in coconut", "coconut pollination",
       "coconut male and female flowers", "coconut spadix", "coconut not setting nuts", "boron for coconut flowering", "bees for coconut pollination"]
RELATED = [("/fruit-dropping/", "Fruit dropping and button shedding", "When buttons and young nuts fall."),
           ("/not-flowering/", "Coconut tree not flowering", "When no spikes appear."),
           ("/coconut-fertilizer/", "Coconut fertilizer", "Doses and calculator.")]
SOURCES = ["ICAR-CPCRI Technical Bulletin on hybridization technique in coconut (Samsudeen, Niral, Sudha and Ranjini): floral biology and pollen germination.",
           "eAgri course notes, HORT282, Lecture 14: Coconut (pollination, receptivity and fruit set).",
           "ICAR-CPCRI Technical Bulletin 40. Boron deficiency in coconut: diagnosis and correction.",
           "Review of coconut flowering and pollination biology (core.ac.uk/download/236019909).",
           "TNAU Agritech Portal. Coconut nutrient management and special problems."]
