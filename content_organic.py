from article import table, callout, steps, checks, cards

PATH = "/organic-coconut-farming/"
KICKER = "Practice guide"
H1 = "Organic Coconut Farming: Manure, Mulch, Green Manure and Pest Control"
TITLE = "Organic Coconut Farming: Manure, Compost and Green Manure | CoconutFertilizer.in"
DESC = "How to grow coconut with organic inputs: FYM, vermicompost, coir pith, husk burial, green manure and neem cake, with doses from ICAR-CPCRI, CDB and KAU."
HERO = ("Coconut basin with a ring of compost, husk mulch and a green manure crop", "Overhead of one basin with compost, mulch and cowpea growing; second shot of husk burial trench.")
QUICK = ("An adult coconut palm is given 50 kg farmyard manure or compost, or 10 to 20 kg vermicompost, per year in the basin. Sowing 100 g cowpea or sunnhemp per basin at monsoon onset and incorporating it adds organic matter and some nitrogen (CDB reports it can replace part of the chemical nitrogen). "
         "Burying 100 to 300 husks or 25 kg coir pith per palm conserves moisture for years. Organic inputs build the soil but are low in potash, so a fully organic garden needs a deliberate plan for potassium.")

SECTIONS = [
("why", "Why organic matter matters so much in coconut", """
<p>Coconut roots are fibrous, shallow and spread mostly within about 2 metres of the trunk. Over 73% of the active roots lie within 2.0 m of the trunk, which is why fertilizer is applied in a circular basin of 1.8 to 2.0 m radius. Organic matter in that zone holds water through the dry season, feeds soil life and improves structure, and every institutional guide treats it as the base of the nutrition programme, not an optional extra.</p>
<p>It also protects against many of the problems on this site. Moisture stress, a major reason for button fall, falls with mulch and husk burial. Micronutrient disorders are milder on soils rich in organic matter. And organic sources release nutrients slowly, which smooths the supply between fertilizer splits.</p>
<p>But organic matter is not a complete fertilizer. Most manures are low in potash compared with what an adult palm needs, which is 1,200 g K<sub>2</sub>O per year. That is the single biggest gap in a purely organic programme, and the one to plan for first.</p>"""),
("inputs", "Organic inputs and doses from the sources", """
""" + table(["Input", "Dose and method", "Source"], [
    ["Farmyard manure or compost", "50 kg per adult palm per year in the basin", "ICAR-CPCRI and CDB (2020)"],
    ["Vermicompost", "10 to 20 kg per adult palm per year; analyses about 1.8% N, 0.21 to 0.3% P, 0.16 to 0.6% K", "CPCRI/CDB (2020)"],
    ["Green manure", "Sow 100 g cowpea or sunnhemp per basin in May to June; incorporate at flowering in August to September; adds 15 to 25 kg biomass; CDB reports it can replace part of the chemical N, depending on biomass and timing", "Malhotra et al. (2017); CDB (2018)"],
    ["Coir pith compost", "25 kg per palm per year; CPCRI recipe: 900 kg coir pith, 100 kg poultry manure, 5 kg lime, 5 kg rock phosphate", "KAU (2011); CPCRI"],
    ["Husk burial", "Bury 100 to 300 husks per palm, concave side up, in trenches 1.5 to 2.0 m from the trunk; effect lasts 5 to 7 years", "KAU (2011); CDB (2025)"],
    ["Basin mulch", "100 husks, 15 dried fronds or 10 cm coir pith over a 1.8 m basin from October to May", "CDB (2025); KAU (2011)"],
    ["Neem cake", "5 kg per palm in disease and mite programmes; 250 g with 250 g sand in leaf axils for rhinoceros beetle", "CDB/CPCRI (2020)"],
]) ),
("potash", "The potassium problem", """
<p>A palm cannot be kept in good bearing without potassium. Organic sources carry less potash than the 1,200 g K<sub>2</sub>O an adult needs each year, so a garden that relies only on manure usually runs short. Coir pith does contain potash, and KAU lists it as a source, but the quantities do not close the gap alone. Options in the sources include muriate of potash applied as per the schedule, or organic potash sources that your state agriculture department accepts for organic certification.</p>
<p>If you are certified organic, check what your certifying body allows before you buy. Rules differ between certification systems, and a product that is fine in conventional farming may not be allowed. We do not give a certification-specific recommendation here.</p>""" + callout("warn", "Organic does not mean untested", "Test soil and the 14th frond about every three years even in an organic garden. A shortage found by a test costs far less to fix than a lost crop.") ),
("plan", "A yearly organic calendar", """
""" + steps([
    ("May to June: sow green manure", "Sow 100 g cowpea or sunnhemp per basin at monsoon onset. Start husk burial trenches."),
    ("August to September: incorporate green manure", "Cut and turn the crop into the basin at flowering. Apply the second manure split."),
    ("September to October: main manure and minerals", "50 kg farmyard manure or 10 to 20 kg vermicompost, magnesium sulphate if indicated, neem cake. Fill leaf axils against rhinoceros beetle (May, September, December)."),
    ("October to May: mulch", "Spread husks, dried fronds or coir pith over the basin to hold moisture through summer."),
    ("Year round: monitor", "Check crowns for pests, and keep drains open before the monsoon."),
]) ),
("pests", "Organic pest and disease management", """
<p>Organic management follows the same principles as the integrated programme: clean crown, trapping, biological control and neem products, with registered materials only where the programme allows them. The sources describe pheromone traps for red palm weevil at about one per hectare with fruit and yeast bait, Metarhizium in manure pits for rhinoceros beetle, Hirsutella and neem-garlic-soap sprays for eriophyid mite, and Trichoderma with neem cake for Ganoderma. For whitefly the advice is a pesticide holiday, yellow sticky traps and a starch spray. See the individual pages: <a href="/red-palm-weevil/">red palm weevil</a>, <a href="/eriophyid-mite/">eriophyid mite</a>, <a href="/bud-rot/">bud rot</a> and <a href="/whitefly/">whitefly</a>.</p>"""),
("limits", "What organic farming cannot promise", """
<p>Organic management reduces cost and improves soil, but yields during the first years of a switch can fall if potash and nitrogen are not replaced. There are also few controlled studies of whole-garden organic coconut in India, so the dose tables above are institutional recommendations for organic inputs within a mixed programme, not proof of a fully organic yield. Keep records, compare with a conventional block if you can, and set your expectation on what you measure.</p>
<p>Price premiums for organic coconut depend on certification and market access, which we cover under market and schemes, not here.</p>"""),
]
FAQ = [
    ("How much organic manure does a coconut tree need?", "An adult palm needs 50 kg farmyard manure or compost, or 10 to 20 kg vermicompost, per year in the basin (ICAR-CPCRI and CDB, 2020)."),
    ("Can I grow coconut fully organically?", "Yes, but potassium is the challenge. Manures supply less potash than the 1,200 g K2O an adult palm needs each year, so plan for it and test regularly."),
    ("Is coconut husk burial useful?", "Yes. Burying 100 to 300 husks per palm in trenches holds moisture and the effect lasts for years (KAU, 2011; CDB, 2025)."),
    ("How does green manure help coconut?", "CDB (2018) reports that cowpea or sunnhemp incorporated at flowering can replace part of the chemical nitrogen. The saving depends on biomass and timing, so do not cut your urea by a fixed percentage without advice."),
    ("How much neem cake for coconut?", "Doses depend on purpose. The sources give 5 kg per palm in mite and disease programmes, and 250 g with sand in leaf axils for rhinoceros beetle."),
    ("What is coir pith compost?", "Coir pith composted with poultry manure, lime and rock phosphate. Apply 25 kg per palm per year (KAU, 2011; CPCRI)."),
    ("Does vermicompost give enough nutrients for coconut?", "It gives about 1.8% N, 0.21 to 0.3% P and 0.16 to 0.6% K, so it builds soil but cannot cover the potash need alone."),
    ("When should I apply organic manure to coconut?", "The main application is with the post-monsoon split in September to October, with green manure incorporated in August to September."),
]
PAS = ["organic fertilizer for coconut tree", "coconut tree manure", "cow dung for coconut tree", "vermicompost for coconut", "coir pith compost coconut", "neem cake for coconut tree",
       "green manure coconut", "coconut husk burial", "organic coconut farming India", "natural fertilizer for coconut"]
RELATED = [("/coconut-fertilizer/", "Coconut fertilizer", "Doses, schedule and calculator."),
           ("/coconut-biostimulant/", "Biostimulants", "What the evidence supports."),
           ("/irrigation-and-soil/", "Irrigation and soil", "Water, drainage and soil pH.")]
SOURCES = ["ICAR-CPCRI and Coconut Development Board (2020). Cultivation Practices for Coconut.",
           "KAU Package of Practices: Crops (2011).",
           "CDB, Indian Coconut Journal (July 2018; April 2025).",
           "Malhotra et al. (2017). Diagnosis and management of soil fertility constraints in coconut. Indian Journal of Agricultural Sciences."]
