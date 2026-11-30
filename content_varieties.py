from article import table, callout, steps, checks, cards

PATH = "/coconut-varieties/"
KICKER = "Choosing planting material"
H1 = "Coconut Varieties in India: Tall, Dwarf and Hybrid Compared"
TITLE = "Coconut Varieties in India: Tall, Dwarf, Hybrid | CoconutFertilizer.in"
DESC = "Compare Indian coconut varieties: West Coast Tall, Chowghat Orange Dwarf, Kalpasree, Chandra Sankara, VHC hybrids, with bearing age, yield, copra and tolerance from ICAR-CPCRI and TNAU."
HERO = ("Three coconut palms side by side: a tall, a dwarf and a hybrid with bunches", "Palm shape comparison and a cut nut from each type showing water and kernel.")
QUICK = ("Indian coconut varieties fall into three groups. Tall palms (West Coast Tall, East Coast Tall, Tiptur Tall) start bearing at 5 to 8 years and live long. Dwarfs (Chowghat Orange Dwarf, Kalpasree, Kalpa Jyothi) bear in about 3 to 4 years and suit tender nut. "
         "Hybrids (Chandra Sankara, Kera Sankara, Kalpa Samrudhi, VHC-1, 2 and 3) bear in 3 to 5 years and give the highest reported yields, but need water and fertilizer. For root (wilt) tracts choose Kalpasree, Kalparaksha or Kalpa Sankara. Yields below are trial figures from the breeding institutes, not promises.")

SECTIONS = [
("choose", "Start with your goal and your conditions", """
<p>No variety is best everywhere. Pick by what you want to sell and what your garden can give the palm. Tender coconut sellers want dwarfs and tender-nut varieties. Copra and mature nut growers look at tall and hybrid palms. If you cannot irrigate in summer, a drought-tolerant tall or a hybrid noted as drought tolerant is safer. If your area has root (wilt), tolerance comes before yield.</p>
""" + table(["Type", "Age to first bearing", "Bearing life", "Best suited to"], [
    ["Tall", "5 to 7 years (CPCRI); 6 to 8 years (West and East Coast Tall)", "About 60 years productive; 75 years or more economic life for West Coast Tall", "Copra, mature nut, rainfed gardens, coastal belts"],
    ["Dwarf", "3 to 4 years; 24 to 30 months for Kalpasree", "About 40 years", "Tender coconut, root (wilt) tracts (some selections)"],
    ["Hybrid", "3 to 5 years (3 for Chandra Sankara, 4 for Kera Sankara and VHC-1)", "Not verified in the sources reviewed", "Irrigated, well-fertilized gardens aiming for high yield"],
]) + """
<p>The age to bearing differs by source and by site, so treat the figures as a range. The nut cycle itself is long: about 32 to 34 months from the first formation of the flower to the opening of the spathe, then about 12 months until the nut is mature.</p>"""),
("tall", "Tall varieties", """
""" + table(["Variety", "Bearing age", "Yield (nuts per palm per year)", "Copra and oil", "Notes and regions"], [
    ["West Coast Tall (WCT)", "6 to 8 years", "Mean about 80 (40 to 100 rainfed)", "165 to 176 g copra; 68% oil", "Drought and pest tolerant; coastal Kerala and Karnataka"],
    ["East Coast Tall (ECT)", "6 to 8 years", "Mean about 70 (40 to 120)", "About 125 g; 64% oil", "Hardy; Tamil Nadu, Andhra Pradesh, Odisha"],
    ["Tiptur Tall", "6 to 7 years", "Mean about 86 (70 to 110)", "About 178 g; 68% oil", "Karnataka"],
    ["Pratap", "7 to 8 years", "About 145", "About 145 g; 68% oil", "Konkan, Maharashtra"],
    ["Banawali Green Round", "7 to 8 years", "Mean about 150 (139 to 160)", "150 to 152 g copra", "Goa, Konkan and coastal Maharashtra"],
    ["Kalpa Dhenu", "5 to 6 years", "86 to 128", "244 to 256 g copra", "Tolerates moisture deficit; Kerala, Tamil Nadu, Andamans, Andhra Pradesh"],
    ["Kalpatharu", "About 6 years", "116 to 149", "175 to 176 g; 67 to 68% oil", "Drought tolerant; Karnataka, Kerala, Tamil Nadu"],
    ["Kalparaksha (semi-tall)", "4 to 5 years", "65 to 87 in root (wilt) tracts; 87 to 101 healthy", "About 185 g; 65.5% oil", "Root (wilt) tolerant"],
]) + callout("note", "Yields are trial means", "These are the figures printed by ICAR-CPCRI and TNAU for trials or released material. Farmer gardens vary widely with water, nutrition, pests and age of the palm.")),
("dwarf", "Dwarf and tender-nut varieties", """
""" + table(["Variety", "Bearing age", "Yield (nuts per palm per year)", "Water and copra", "Notes"], [
    ["Chowghat Orange Dwarf (COD)", "3 to 4 years", "63 to 65; 112 to 192 under irrigation", "350 to 400 ml water; 99 to 150 g copra", "Mite tolerant; drought sensitive"],
    ["Chowghat Green Dwarf (CGD)", "3 to 4 years", "Mean about 66 (30 to 107)", "About 80 ml sweet water", "High tolerance to root (wilt)"],
    ["Malayan Yellow Dwarf (MYD)", "About 4 years", "Mean about 66 (35 to 90)", "About 140 g copra", "Mite tolerant; seed gardens in Kerala"],
    ["Kalpasree", "24 to 30 months", "90 to 107 in root (wilt) tracts", "About 96 g copra", "Root (wilt) resistant"],
    ["Kalpa Jyothi (tender)", "About 3 years", "114 to 169", "About 380 ml water", "Kerala, Karnataka, Assam"],
    ["Kalpa Surya (tender)", "3 to 4 years", "123 to 182", "About 400 ml water", "Kerala, Karnataka, Tamil Nadu"],
    ["Kalpa Suvarna (tender)", "30 to 36 months", "108 to 130", "About 431 ml water", "Kerala, Karnataka"],
    ["Gouthami Ganga (tender)", "About 36 months", "80 to 90", "About 467 ml water", "Coastal Andhra Pradesh"],
]) + """
<p>Tender coconut is harvested about six to seven months after the spathe opens. For tender nut, water volume and sweetness matter, and the figures above give the range reported by the breeding institute. Check how the buyer in your area judges quality before choosing.</p>"""),
("hybrid", "Hybrid varieties", """
""" + table(["Hybrid (parents)", "Bearing age", "Yield (nuts per palm per year)", "Notes"], [
    ["Chandra Sankara (COD x WCT)", "3 years", "110 to 210 (mean about 116)", "Needs summer irrigation; Kerala, Karnataka, Tamil Nadu, Assam"],
    ["Kera Sankara (WCT x COD)", "4 years", "108 to 213", "Drought tolerant; Kerala, Karnataka, Maharashtra, Andhra Pradesh"],
    ["Chandra Laksha (LCT x COD)", "4 to 5 years", "109 to 175", "Drought tolerant"],
    ["Kalpa Samrudhi (MYD x WCT)", "3 to 4 years", "117 to 141", "Drought tolerant, high nitrogen-use efficiency"],
    ["Kalpa Sankara (CGD x WCT)", "3 to 4 years", "84 to 112; mean 85 in root (wilt) tracts", "Root (wilt) and drought tolerant"],
    ["VHC-1 (ECT x MGD)", "4 years", "Mean about 98", "Bunches need support; Tamil Nadu"],
    ["VHC-2 (ECT x MYD)", "4 years", "Mean about 107", "Tamil Nadu"],
    ["VHC-3 (ECT x MOD)", "Not verified", "Mean about 156", "Tamil Nadu"],
    ["Godavari Ganga (ECT x GBGD)", "4 to 5 years", "About 140", "Andhra Pradesh"],
]) + """
<p>Hybrids respond to water and nutrition. Their fertilizer dose is higher (see the <a href='/coconut-fertilizer/'>fertilizer guide</a>), so budget for inputs as well as seedlings.</p>"""),
("buy", "Buying true-to-type seedlings", """
""" + steps([
    ("Choose the variety for your site", "Match root (wilt) tolerance, drought tolerance and use (tender, copra) to your garden."),
    ("Buy from a trusted source", "Ask for seedlings from ICAR-CPCRI, state agriculture universities, the Coconut Development Board or a nursery that can show seed-garden records."),
    ("Check the seedling", "Look for a collar girth of about 10 to 12 cm and at least six leaves at 9 to 12 months."),
    ("Check the movement rules", "Do not bring seedlings out of root (wilt) endemic areas."),
    ("Plan the garden", "Use the <a href='/coconut-spacing-and-plants-per-acre/'>spacing guide</a> for palm numbers per acre."),
]) ),
]
FAQ = [
    ("Which coconut variety is best in India?", "There is no single best. Tall suits copra and rainfed gardens, dwarfs suit tender nut, and hybrids give the highest trial yields with good care."),
    ("Which coconut variety gives the most nuts?", "ICAR-CPCRI and TNAU report hybrids such as Chandra Sankara, Kera Sankara and VHC-3 at the top of trial yields, under irrigation and fertilizer."),
    ("Which variety is best for tender coconut?", "Chowghat Orange Dwarf, Kalpa Jyothi, Kalpa Surya, Kalpa Suvarna and Gouthami Ganga are the tender-nut varieties listed by ICAR-CPCRI."),
    ("Which coconut variety tolerates root wilt?", "Kalpasree, Kalparaksha and Kalpa Sankara."),
    ("How long before a coconut palm bears?", "Dwarfs about 3 to 4 years, hybrids 3 to 5 years and tall palms 5 to 8 years."),
    ("Which varieties tolerate drought?", "The sources list Kalpa Dhenu, Kalpatharu, Kera Sankara, Chandra Laksha, Kalpa Samrudhi and West Coast Tall as drought tolerant."),
    ("Is a hybrid better than a tall?", "Hybrids bear earlier and yield more in trials, but need more water and nutrition and give less margin for neglect."),
    ("Which variety suits Gujarat or Maharashtra Konkan?", "The sources name Pratap and Banawali Green Round for Konkan and Goa. For Gujarat, ask the CDB state centre at Junagadh for locally proven material."),
]
PAS = ["coconut varieties in india", "dwarf tall and hybrid coconut", "tender coconut variety", "chowghat orange dwarf", "east coast tall coconut", "best coconut variety for high yield", "coconut hybrid varieties kerala", "kalpa coconut varieties", "coconut variety tamil nadu"]
RELATED = [("/coconut-spacing-and-plants-per-acre/", "Palms per acre", "Spacing and palm numbers."),
           ("/coconut-fertilizer/", "Coconut fertilizer", "Dose for talls and hybrids."),
           ("/root-wilt/", "Root (wilt) disease", "Why tolerance matters.")]
SOURCES = ["ICAR-CPCRI. Coconut Varieties (cpcri.gov.in).",
           "ICAR-CPCRI (2016). Technical Bulletin 104, and (1998) Technical Bulletin 34.",
           "TNAU Agritech Portal. Coconut varieties and plantation crop varieties.",
           "ICAR-CPCRI and Coconut Development Board (2020). Cultivation Practices for Coconut."]
