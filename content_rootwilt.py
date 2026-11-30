from article import table, callout, steps, checks, cards

PATH = "/root-wilt/"
KICKER = "Disease guide"
H1 = "Coconut Root (Wilt) Disease: Symptoms, Spread and What Official Sources Advise"
TITLE = "Coconut Root (Wilt) Disease: Symptoms and Management | CoconutFertilizer.in"
DESC = "Root (wilt) disease of coconut explained: flaccid, ribbed leaflets, a phytoplasma cause, no cure, and ICAR-CPCRI advice on roguing, tolerant varieties and nutrition."
HERO = ("Coconut palm with flaccid, yellowing, ribbed leaflets in a Kerala garden", "Close-up of a ribbed, drooping leaflet; wide shot of an affected garden.")
QUICK = ("Root (wilt) is a phytoplasma disease that makes leaflets flaccid and ribbed, then yellow, and cuts nut yield and kernel thickness. It has no cure. "
         "ICAR-CPCRI and CDB advise removing palms that give fewer than 10 nuts a year, planting tolerant varieties (Kalparaksha, Kalpasree, Kalpa Sankara), and giving affected gardens balanced nutrition "
         "(500:300:1,250 g NPK plus 1 kg magnesium sulphate per palm, with 25 kg farmyard manure) and summer irrigation, which slows the decline but does not cure the palm. Never move seedlings out of endemic areas.")

SECTIONS = [
("what", "What root (wilt) is", """
<p>Root (wilt) disease is caused by a phytoplasma, a very small bacterium-like organism that lives in the food-conducting tissue of the palm. Despite the name, the first visible signs are in the leaves, not the roots. The disease is largely a problem of Kerala, where it has affected a large share of the coconut area, and it has been reported spreading into neighbouring parts of Tamil Nadu. The vectors named in the CPCRI material are a lace bug and a plant hopper, which carry the organism from palm to palm.</p>
<p>The disease does not usually kill a palm quickly. It lowers yield year after year, so the loss is slow and easy to under-estimate. Affected palms bear fewer nuts, the nuts are smaller and the kernel is thin. That is why official advice centres on managing affected gardens, removing the worst palms and replanting with tolerant material.</p>"""),
("identify", "How to recognise it", """
""" + checks([
    "Leaflets lose firmness and hang down flaccid, and the leaflet blade shows a ribbed or corrugated look (flaccidity and ribbing).",
    "The leaflets turn yellow, starting with the older leaves, then the tips dry.",
    "Nut size and number decrease, kernel is thin, and the palm may stop bearing.",
    "The condition occurs in a known endemic area and affects a group of palms, not one palm alone.",
]) + """
<p>Because many things make coconut leaves turn yellow, look at the pattern. Yellowing from a nutrient shortage can be corrected by fertilizer, and a palm with root (wilt) will not respond to a nutrient dose alone. The <a href='/yellow-leaves/'>yellow leaves guide</a> helps separate the two. When you are not sure, ask your KVK or the CPCRI station at Kasaragod to confirm.</p>"""),
("manage", "What the official sources advise", """
<p>No cure for the phytoplasma is described in the sources reviewed for this page. The advice is to reduce the loss and not spread the disease.</p>
""" + table(["Action", "What the CPCRI and CDB manual says"], [
    ["Rogue the weakest palms", "Remove palms yielding fewer than 10 nuts per year, since they give little and remain a source of infection."],
    ["Replant with tolerant varieties", "Kalparaksha, Kalpasree and Kalpa Sankara are named tolerant material for root (wilt) tracts."],
    ["Nutrition", "NPK of about 500:300:1,250 g per palm per year, plus 1 kg magnesium sulphate and 25 kg farmyard manure."],
    ["Water", "Irrigate through the summer months, because dry-season stress worsens decline."],
    ["Movement of planting material", "Do not move seedlings out of root (wilt) endemic areas."],
]) + callout("note", "What nutrition can and cannot do", "A good nutrition and irrigation programme keeps affected palms producing longer and may lift yield. It does not remove the phytoplasma. Judge it by the nut count of the whole garden over several seasons.") + """
<p>Replanting is supported by the Coconut Development Board under its replanting and rejuvenation scheme. Support amounts and conditions change, so confirm the current norms at your nearest CDB state centre before you remove palms.</p>"""),
("varieties", "Tolerant varieties", """
""" + table(["Variety", "Type", "Reported yield in root (wilt) tracts", "Source note"], [
    ["Kalpasree", "Dwarf, selection from Chowghat Green Dwarf", "90 to 107 nuts per palm per year", "Reported resistant in Kerala root (wilt) tracts (ICAR-CPCRI)"],
    ["Kalparaksha", "Semi-tall, selection from Malayan Green Dwarf", "65 to 87 nuts per palm in affected gardens; 87 to 101 in healthy", "Root (wilt) tolerant (ICAR-CPCRI)"],
    ["Kalpa Sankara", "Hybrid, Chowghat Green Dwarf x West Coast Tall", "84 to 112 nuts per palm; mean 85 in affected tracts", "Root (wilt) and drought tolerant (ICAR-CPCRI)"],
]) + """
<p>These are results reported by the breeding institute under its trial conditions. Your own result depends on soil, water and how much disease is already around. Ask a CPCRI-linked nursery or the CDB for true-to-type seedlings and be wary of seedlings sold without a source.</p>"""),
("area", "Quarantine, reporting and support", """
<p>Because the disease spreads by insect vectors and by infected planting material, quarantine and reporting are part of management. Suspected exotic pests and diseases should be reported to ICAR-CPCRI at Kasaragod, to the Directorate of Plant Protection, Quarantine and Storage, or to the Coconut Development Board. Do not rely on a nursery or neighbour who cannot tell you where the seedlings came from.</p>
<p>The cost of managing an affected garden is real. A Coconut Development Board report (Indian Coconut Journal, July 2024) describes an integrated root (wilt) management package costing about ₹36,920 per acre per year and giving a net return of about ₹93,768 per acre per year in the study it reports. Treat that as one published case, not a promise for your garden, because it depends on your yield, prices and how far the disease has progressed.</p>
<p>For replanting, the CDB scheme described in its 2024 to 25 annual report offers support of up to ₹54,000 per hectare over two years for removing senile or diseased palms (₹1,000 per palm, up to 32 palms per hectare), rejuvenation and replanting. Norms are revised from time to time, so confirm them before you act.</p>"""),
("lookalikes", "Look-alikes", """
""" + cards([
    ("Nutrient", "Potassium or magnesium deficiency", "Colour pattern on older leaves, but leaflets stay firm. A leaf test and the right nutrient will improve it."),
    ("Disease", "Ganoderma basal stem rot", "Yellowing with drooping fronds and bleeding at the base of the trunk; fatal."),
    ("Water", "Drought or waterlogging", "Droop and yellowing with no ribbing, improving when water is corrected."),
    ("Pest", "Whitefly or mite", "Sooty mould or fissured nuts, which have clear signs on the underside of leaves or nuts. See <a href='/whitefly/'>whitefly</a> and <a href='/eriophyid-mite/'>mite</a>."),
]) ),
("mistakes", "Common mistakes", """
<p>The biggest mistake is believing a product can cure the disease. Sellers sometimes claim a tonic or spray reverses root (wilt). No source reviewed here supports that, and money spent on it is better put into replanting with tolerant material. The second mistake is keeping very low-yielding palms because they are still alive. The third is carrying seedlings out of an endemic area, which risks introducing the disease to a clean region.</p>"""),
]
FAQ = [
    ("What causes root wilt disease in coconut?", "A phytoplasma, spread by a lace bug and a plant hopper according to the CPCRI material."),
    ("Is there a cure for coconut root wilt?", "No cure is described in the sources. Management reduces loss and replanting with tolerant varieties restores production."),
    ("What are the symptoms of root wilt?", "Flaccid, ribbed leaflets that turn yellow, with fewer and smaller nuts and thin kernel."),
    ("Which coconut varieties tolerate root wilt?", "ICAR-CPCRI names Kalparaksha, Kalpasree and Kalpa Sankara."),
    ("When should I remove a root wilt palm?", "The manual advises removing palms yielding fewer than 10 nuts per year."),
    ("What fertilizer helps root wilt affected palms?", "The manual gives about 500:300:1,250 g NPK, 1 kg magnesium sulphate and 25 kg farmyard manure per palm, with summer irrigation."),
    ("Can I move seedlings from Kerala to another state?", "Official advice is never to move seedlings out of root wilt endemic zones."),
    ("Is root wilt the same as bud rot?", "No. Bud rot is a fungal-type rot of the growing bud. Root wilt is a phytoplasma disease with a slow decline."),
]
PAS = ["coconut root wilt disease", "root wilt disease of coconut treatment", "coconut root wilt symptoms", "kalparaksha coconut", "kalpasree coconut", "coconut veru chhedi", "coconut disease kerala", "root wilt tolerant coconut varieties"]
RELATED = [("/coconut-varieties/", "Coconut varieties", "Compare tall, dwarf and hybrid."),
           ("/yellow-leaves/", "Yellow leaves", "Nutrient versus disease."),
           ("/bud-rot/", "Bud rot", "A different, fatal crown disease.")]
SOURCES = ["ICAR-CPCRI and Coconut Development Board (2020). Cultivation Practices for Coconut.",
           "ICAR-CPCRI. Coconut varieties and hybrids, and Technical Bulletin 104 (2016).",
           "Coconut Development Board. Indian Coconut Journal, June 2024."]
