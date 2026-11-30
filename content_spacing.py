from article import table, callout, steps, checks, cards

PATH = "/coconut-spacing-and-plants-per-acre/"
KICKER = "Planting guide"
H1 = "How Many Coconut Palms Per Acre: Spacing, Pit Size and Palm Count"
TITLE = "How Many Coconut Trees Per Acre: Spacing Guide | CoconutFertilizer.in"
DESC = "Coconut palms per acre at 7.5 m x 7.5 m (about 71 to 72), triangular (about 80), 9 m and hedge systems, with pit sizes by soil type and why sources print slightly different counts."
HERO = ("Aerial view of a coconut plantation planted on a neat square grid", "Overhead drone shot of rows, plus a ground view of a marked planting pit.")
QUICK = ("At the standard 7.5 m x 7.5 m square spacing an acre holds about 71 to 72 palms (175 to 177 per hectare). A triangular layout at 7.5 to 7.6 m holds about 80 to 82 palms per acre. "
         "A 9 m x 9 m square gives about 49 to 50 per acre. Sources print slightly different counts because they round or allow for borders. Plant 9 to 12 month seedlings in pits of about 1 m on each side (1.2 m in laterite, 0.75 m in sandy soil), and raise the planting site at least 1 m above the water table in low-lying land.")

SECTIONS = [
("short", "The short answer by layout", """
<p>The count depends on the layout. Square planting puts a palm at each corner of a square. Triangular (equilateral) planting offsets alternate rows, so palms are closer together without losing the spacing between neighbours, and fits about 15 percent more palms on the same land. Hedge systems pack palms into rows with wide alleys between.</p>
""" + table(["Layout", "Spacing", "Palms per hectare", "Palms per acre", "Source"], [
    ["Square (standard)", "7.5 m x 7.5 m", "177 (CPCRI and CDB); 175 (TNAU)", "About 71.6; 70.8 (TNAU)", "CDB Indian Coconut Journal (2018); TNAU (2013)"],
    ["Triangular", "7.5 m (CPCRI) or 7.6 m (KAU)", "197 to 202 (CPCRI); 198 (KAU)", "About 79.7 to 81.7; 80.1 (KAU)", "CDB (2018); KAU Package of Practices (2011)"],
    ["Square, wide", "9 m x 9 m", "124 (CPCRI); 120 (KAU)", "About 50.2; 48.6 (KAU)", "ICAR-CPCRI; KAU (2011)"],
    ["Single hedge", "5 m x 9 to 10 m", "220 (KAU)", "About 89", "KAU (2011)"],
    ["Double hedge", "5 m x 5 m x 9 m", "280 (KAU)", "About 113", "KAU (2011)"],
]) + callout("note", "Why the numbers differ", "Pure geometry gives 177.8 palms per hectare for a 7.5 m square and about 205 for a 7.5 m triangular layout. Printed figures such as 175, 177, 198 or 202 come from different rounding and from allowing room at field edges, roads and channels. Use the count from your own plan, and count the palms actually planted.") + """
<p>To convert, divide hectares by 2.471 to get acres. A palm count of 177 per hectare is therefore about 71.6 per acre. On a 1.5 acre plot with an irregular edge you will plant fewer than the grid figure suggests.</p>"""),
("how", "How to work out your own count", """
""" + steps([
    ("Measure the usable area", "Use the plantable area after leaving space for bunds, channels, paths and buildings."),
    ("Choose the layout", "Square is simpler to mark and intercrop. Triangular fits more palms but makes some intercrop operations harder."),
    ("Divide the area by the area per palm", "For a square, area per palm is spacing times spacing. For a triangular layout it is about 0.866 times the spacing squared."),
    ("Allow for edges", "Expect to lose a few palms at irregular boundaries."),
    ("Write the count down", "Use the same number for fertilizer planning with the <a href='/coconut-fertilizer/'>calculator</a>, entering living palms rather than planned palms."),
]) + """
<p>The fertilizer calculator asks for palms per acre. If some palms have died or were never planted, the correct figure is the number actually standing, because the dose is per palm.</p>"""),
("pit", "Pit size by soil type", """
""" + table(["Soil", "Pit size", "What the source adds"], [
    ["Loamy soil, low water table", "1.0 x 1.0 x 1.0 m", "Fill to 50 to 60 cm with topsoil; two layers of husk at the bottom (CDB 2018)"],
    ["Laterite or rocky soil", "1.2 x 1.2 x 1.2 m", "KAU advises 2 kg common salt per pit about six months before planting to soften the soil"],
    ["Sandy soil", "0.75 x 0.75 x 0.75 m", "10 kg organic matter per pit in the first three years (KAU 2011)"],
    ["Waterlogged or low-lying land", "Mound or surface planting at least 1 m above the water level", "Dig inter-row drains 30 to 45 cm deep (KAU, TNAU)"],
]) + """
<p>Pit volume is about 1.0 to 1.2 cubic metres for standard soils. Smaller pits in sandy soil are not an error: sand drains freely, and a deep pit may give a root zone that dries out.</p>"""),
("seedling", "Seedling and planting basics", """
<p>Plant seedlings that are 9 to 12 months old, with a collar girth of at least 10 to 12 cm and six or more leaves. Plant at the start of the rainy season if you are not irrigating, and make sure the seed nut is not buried so deep that the growing point is covered by soil. Water new plantings through the first dry season. After planting, young palms need protection from sun, from rodents and from water standing in the pit.</p>
<p>Choose the variety first, because spacing depends on the palm type. Tall varieties grow bigger crowns, and hybrids with large crowns may need more room if you plan intercrops. See the <a href='/coconut-varieties/'>variety guide</a>.</p>"""),
("intercrop", "Spacing and intercropping", """
<p>Wider spacing leaves more light for intercrops in the early years, and the CDB and state universities describe different intercrops for different palm ages. As a rough guide, annual crops such as groundnut, sesame and tubers suit palms under about 3 to 7 years (KAU and TNAU give different limits), and shade-tolerant crops such as banana, pineapple, black pepper, cocoa and nutmeg are described for mature gardens above about 18 years where light transmission is adequate. Every intercrop needs its own water and fertilizer.</p>
<p>Hedge planting leaves a wide alley for crops or fodder and fits small holdings that want a mix, but it needs more attention to nutrition because the palms are crowded in the row.</p>"""),
("mistakes", "Common mistakes", """
<p>The first mistake is planting too close in the hope of more nuts. Crowded palms shade each other, produce fewer nuts and invite disease. The second is relying on a printed palm count without checking what is planted. The third is using the same pit size for all soils. The fourth is planting a hybrid at tall spacing but giving it tall-palm care: hybrids need the higher dose and irrigation described in the fertilizer guide.</p>"""),
]
FAQ = [
    ("How many coconut trees per acre?", "About 71 to 72 at 7.5 m x 7.5 m square spacing, about 80 to 82 at triangular spacing, and about 49 to 50 at 9 m x 9 m."),
    ("How many coconut trees per hectare?", "About 175 to 177 at the standard square spacing and about 197 to 202 in a triangular layout."),
    ("What is the best spacing for coconut?", "7.5 m x 7.5 m square is the standard in the ICAR-CPCRI and CDB material. Choose wider spacing if you plan intercrops."),
    ("What size pit is needed for coconut?", "About 1 m cube in loam, 1.2 m in laterite and 0.75 m in sandy soil."),
    ("Why do sources show 175 and 177 palms per hectare?", "Different institutions round or allow for borders. The geometric figure is about 177.8."),
    ("Can I plant coconut closer for more income?", "Crowding lowers yield per palm and raises disease risk. The sources recommend the standard spacings or hedge systems with proper nutrition."),
    ("How deep should a coconut seedling be planted?", "Plant so the seed nut is covered but the growing point is not buried by soil. Follow your nursery or KVK instruction."),
    ("What age seedling should I plant?", "Seedlings of 9 to 12 months with a collar girth of at least 10 to 12 cm and six leaves."),
]
PAS = ["how many coconut trees per acre", "coconut spacing", "coconut plantation spacing in india", "coconut trees per hectare", "coconut planting distance", "coconut pit size", "triangular planting coconut", "how many coconut trees in 1 acre", "coconut tree spacing tamil nadu"]
RELATED = [("/coconut-fertilizer/", "Coconut fertilizer", "Dose and calculator by palms per acre."),
           ("/coconut-varieties/", "Coconut varieties", "Pick the right palm type."),
           ("/irrigation-and-soil/", "Irrigation and soil", "Water for young and adult palms.")]
SOURCES = ["Coconut Development Board. Indian Coconut Journal, July 2018.",
           "KAU Package of Practices: Crops (Oilseeds), 2011.",
           "TNAU Agritech Portal. Coconut crop production (2013).",
           "ICAR-CPCRI. Coconut cultivation practices."]
