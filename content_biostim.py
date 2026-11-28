from article import table, callout, steps, checks, cards

PATH = "/coconut-biostimulant/"
KICKER = "Evidence guide"
H1 = "Coconut Biostimulants and Biofertilizers: What the Evidence Supports"
TITLE = "Coconut Biostimulant and Biofertilizer: What Works | CoconutFertilizer.in"
DESC = "Humic acid, seaweed, amino acids, Azospirillum, PSB and AM fungi for coconut: what is validated, what is promising and what has no adult-palm yield evidence."
HERO = ("Basin of an adult coconut palm showing manure, mulch and a biofertilizer application", "Overhead shot of the basin with compost ring and husk mulch; second shot of a nursery seedling trial.")
QUICK = ("For coconut, Azospirillum, phosphate-solubilising bacteria (PSB) and arbuscular mycorrhizal (AM) fungi are validated by ICAR-CPCRI and TNAU in their package of practices. "
         "Humic acid has shown better seedling vigour in nursery studies, but we found no controlled adult-palm nut-yield trials for humic acid, liquid seaweed extracts or amino acid products. "
         "None of them replaces the balanced NPK dose, organic manure and irrigation. Use them as an add-on, not a rescue.")

SECTIONS = [
("what", "What is a biostimulant, and how is it different from a fertilizer?", """
<p>A fertilizer supplies nutrients such as nitrogen, phosphorus and potassium in amounts the plant takes up and removes in its crop. A biostimulant is a product used in small amounts to help the plant use nutrients better, cope with stress or grow more vigorously. Humic substances, seaweed extracts and protein hydrolysates (amino acid products) are the best-known groups. Biofertilizers are a related group: living micro-organisms such as Azospirillum, phosphate-solubilising bacteria and mycorrhizal fungi that help nutrients become available in the root zone.</p>
<p>The difference matters in a perennial crop like coconut. A palm removes large quantities of potassium and nitrogen every year in nuts and leaves. A small dose of a biostimulant cannot replace that removal. At best it improves how efficiently the palm uses what you supply.</p>
<p>It also matters how evidence is gathered. A trial on nursery seedlings over a few months is easy to run. A trial on adult palms that measures nut yield over several years, with replication, is slow and costly. Many biostimulant claims rest only on the first kind of trial, so be careful with claims that jump from seedling vigour to adult yield.</p>"""),
("evidence", "The evidence, product by product", """
""" + table(["Product", "What the sources support", "Status for adult nut yield"], [
    ["Azospirillum", "50 to 100 g per palm twice a year is in the ICAR-CPCRI and TNAU package of practices to improve nutrient availability in the root zone", "Recommended in package of practices"],
    ["Phosphate-solubilising bacteria (PSB / Kera Probio)", "25 g per seedling; 50 to 100 g per palm (CPCRI/CDB, 2020)", "Recommended in package of practices"],
    ["AM fungi (KerAM)", "50 g per seedling or palm (CPCRI/CDB, 2020)", "Recommended in package of practices"],
    ["Humic acid", "30% humic acid improved seedling vigour in a nursery study (CABI, 2017)", "Not verified: no adult-palm nut-yield trials found"],
    ["Liquid seaweed extract", "Only bulk seaweed manure was tested, in 1975", "Not verified"],
    ["Amino acids and protein hydrolysates", "No controlled coconut trial found in the sources we reviewed", "Not verified"],
    ["Potassium-mobilising bacteria (KMB)", "Presence in the root zone was studied in 2016; no trial replacing muriate of potash", "Not verified"],
]) + callout("note", "Why we say &quot;not verified&quot;", "This site reports only what we could trace to a primary source. &quot;Not verified&quot; does not mean a product does not work. It means we found no controlled adult-palm evidence to quote. Where a product has a registration or a label claim, follow the label, and ask the supplier for trial data from coconut in your region.")),
("use", "How to use biofertilizers properly", """
<p>Living products fail more often from poor handling than from poor design. Keep them in a cool, shaded place and use them before the expiry date. Mix them into moist farmyard manure or compost, not into dry soil or alongside chemical fungicides, and apply them in the basin soil, then irrigate lightly. Do not mix them with strong fertilizers, because high salt concentrations harm the organisms.</p>
<p>The CPCRI/CDB doses above are per palm per year and are an addition to the normal NPK dose, not a substitute. Integrated nutrient management means using organic manure, green manure, biofertilizers and chemical fertilizer together so that each does a part of the job. The CPCRI sources credit green manure with replacing up to 30% of chemical nitrogen, which is a much better documented saving than any biostimulant offers.</p>
""" + steps([
    ("Fix the basics first", "Balanced NPK with full potash, 50 kg manure, irrigation and the right soil pH."),
    ("Add green manure", "Sow 100 g cowpea or sunnhemp per basin at monsoon onset and incorporate at flowering."),
    ("Add validated biofertilizers", "Azospirillum, PSB and AM fungi at the package of practices doses."),
    ("Try any other product on a small block", "Compare with an untreated block of similar palms for at least a year before scaling."),
    ("Keep records", "Dates, doses, rainfall and nut counts."),
]) ),
("test", "How to test a biostimulant claim on your own farm", """
<p>The most reliable test is simple. Choose two groups of similar palms: same variety, same age, same soil and same irrigation. Treat one group with the product and leave the other alone. Count nuts per palm, over at least twelve months, because palms vary a lot from season to season. Note the cost of the product and the application labour, and compare the extra nuts with the extra cost.</p>
<p>A few red flags should make you cautious. Claims of a large percentage yield increase with no source. Claims that a product replaces most of your fertilizer. Photographs that do not say which palm, which year or which dose. Testimonials from a different crop. And any promise or guarantee of results; honest suppliers talk about individual farmer experiences, not promises.</p>"""),
("faq-misc", "Where biostimulants sit in a coconut programme", """
<p>Think of coconut nutrition as a pyramid. The base is water, drainage and soil pH. Above it sits organic matter and mulch. Next come the balanced NPK doses by palm age, with micronutrients when tests call for them. Only on top of that does an optional layer of biofertilizers and biostimulants make sense. A farmer who skips the base and buys the top layer pays for a product that has nothing to work on.</p>
<p>That is also how to judge value. The best return in most gardens comes from fixing a missing irrigation, a missing potash split or a missing organic manure, which the sources show clearly. Biostimulants may add something on top, and we will update this page if primary trial evidence becomes available.</p>"""),
]
FAQ = [
    ("Do biostimulants increase coconut yield?", "For adult coconut palms we found no controlled nut-yield trials for humic acid, seaweed extract or amino acid products, so we mark them not verified. Azospirillum, PSB and AM fungi are recommended in the ICAR-CPCRI and TNAU package of practices."),
    ("Is humic acid good for coconut?", "Humic acid improved seedling vigour in a nursery study (CABI, 2017). There are no adult-palm yield trials we could verify."),
    ("Can seaweed extract replace fertilizer in coconut?", "No evidence supports that. Only bulk seaweed manure has been tested in coconut, in 1975."),
    ("How much Azospirillum should I give a coconut palm?", "The package of practices gives 50 to 100 g per palm twice a year (CPCRI/CDB, 2020)."),
    ("What is PSB for coconut?", "Phosphate-solubilising bacteria that make soil phosphorus more available. The dose is 25 g per seedling and 50 to 100 g per palm."),
    ("Can I mix biofertilizer with urea?", "No. Strong fertilizers and chemical fungicides can kill the organisms. Mix with moist manure and apply separately."),
    ("Are amino acid sprays useful for coconut?", "We found no controlled coconut trial, so the benefit is not verified."),
    ("What helps coconut more than a biostimulant?", "Regular irrigation, the full potash dose, organic manure and green manuring. The CPCRI sources credit green manure with replacing up to 30% of chemical nitrogen."),
]
PAS = ["biostimulant for coconut tree", "humic acid for coconut", "seaweed extract coconut", "amino acid fertilizer coconut", "Azospirillum for coconut", "PSB for coconut tree",
       "mycorrhiza coconut", "organic booster for coconut", "best tonic for coconut tree", "coconut growth promoter"]
RELATED = [("/organic-coconut-farming/", "Organic coconut farming", "Manure, mulch and green manure."),
           ("/coconut-fertilizer/", "Coconut fertilizer", "Doses and calculator."),
           ("/fruit-setting/", "Fruit setting problems", "Causes of flower and nut drop.")]
SOURCES = ["ICAR-CPCRI and Coconut Development Board (2020). Cultivation Practices for Coconut (biofertilizer doses).",
           "TNAU Crop Production Guide, coconut (biofertilizers).",
           "CABI (2017). Humic acid and coconut seedling vigour (nursery study).",
           "CDB, Indian Coconut Journal (July 2018). Green manuring in coconut."]
