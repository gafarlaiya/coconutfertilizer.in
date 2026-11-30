from article import table, callout, steps, checks, cards

PATH = "/bud-rot/"
KICKER = "Disease guide"
H1 = "Coconut Bud Rot: Symptoms, Prevention and Official Management"
TITLE = "Coconut Bud Rot: Symptoms, Prevention and Control | CoconutFertilizer.in"
DESC = "How to recognise coconut bud rot early, why it is fatal once the growing point is lost, and what ICAR-CPCRI recommends: Bordeaux mixture, Trichoderma and sanitation."
HERO = ("Coconut crown with a yellowed, drooping spindle leaf beside a healthy crown", "Close-up of the central spindle, then a cut section of the rotted crown base.")
QUICK = ("Bud rot is caused by the fungus-like organism Phytophthora palmivora. It rots the central bud, the spindle leaf yellows, hangs and pulls out with a foul smell, and a palm that loses its growing point dies. "
         "ICAR-CPCRI advice is preventive: keep the crown clean, pour 300 ml of 1% Bordeaux mixture into the spindle region before the monsoon (May to June) and again after 45 days, "
         "or place two Trichoderma harzianum cakes in the crown every two months. Burn dead crowns. Act at the first yellowing of the spindle, not after it falls.")

SECTIONS = [
("what", "What bud rot is and why it is serious", """
<p>A coconut palm has a single growing point, the bud at the centre of the crown. Every new leaf, flower spike and nut comes from it. Unlike many crops, a coconut cannot send up a replacement shoot if that bud is destroyed, so a palm whose bud has rotted is lost. That is why bud rot is treated as a fatal disease and why the official advice is built around prevention.</p>
<p>The cause is <i>Phytophthora palmivora</i>, an organism that behaves like a fungus and thrives in cool, wet, humid weather. It is carried by rain splash and wind, and wounds on the crown give it an entry point. ICAR-CPCRI notes that damage by the rhinoceros beetle, which leaves V-shaped cuts in young fronds, can predispose the crown to infection, which is one reason pest control and bud rot control go together.</p>
<p>The disease is mainly a problem of the wet season and of regions with heavy, prolonged monsoon rain. In dry months the risk is lower, but a palm infected late in the rains may only show clear signs weeks afterwards.</p>"""),
("identify", "How to recognise it early", """
<p>The first visible sign is on the youngest leaves. The central spindle leaf loses its normal upright green and turns pale yellow, then brown. It becomes limp, bends over and can be pulled out of the crown with very little force. The base of the pulled spindle is soft, wet and rotten, and gives off a strong foul smell. The older, outer fronds stay green for some time, which is why farmers often miss the problem until the whole crown collapses.</p>
""" + checks([
    "The youngest (spindle) leaf is yellow, drooping or has fallen over while older leaves are still green.",
    "The spindle pulls out easily and its base is wet, soft and smells bad.",
    "Young nuts and buttons may shed and the next leaves that open are small or deformed.",
    "Heavy rain, cloudy weather and high humidity have recently been common in your area.",
]) + """
<p>Early detection matters because the preventive treatments below protect a healthy crown. Once the rot has reached the growing point, the sources do not describe a cure. The aim then is to stop the infection spreading to neighbouring palms.</p>"""),
("manage", "What ICAR-CPCRI and CDB recommend", """
<p>The recommendations summarised below come from the ICAR-CPCRI and Coconut Development Board cultivation manual (2020) and the CIB&amp;RC registration lists. They are listed for information. Your KVK or state agriculture department gives the instruction for your district.</p>
""" + table(["Step", "What the source says", "When"], [
    ["Sanitation", "Remove and burn the rotted spindle and dead crowns so spores do not remain in the garden.", "As soon as found"],
    ["Bordeaux mixture", "Pour about 300 ml of 1% Bordeaux mixture into the spindle region.", "Before the monsoon (May to June) and again after 45 days"],
    ["Biological option", "Place two Trichoderma harzianum cakes (strain CPTD 28) in the crown.", "Repeat every two months"],
    ["Registered fungicide", "Copper oxychloride 50% WP is registered for coconut in the CIB&amp;RC list of 30 September 2026. Follow the current label for dose.", "As the label directs"],
]) + callout("warn", "Check the label, not an old manual", "Older extension guides mention chemicals that are now banned or not registered for coconut. Chlorothalonil does not appear as registered for coconut in the CIB&amp;RC list used here. Always read the label on the pack and ask your KVK before spraying.") + """
<p>Bordeaux mixture is a copper-and-lime preparation. It is prepared fresh and used the same day, and an incorrectly mixed batch can burn tissue or work poorly. If you have not made it before, ask your agriculture department or KVK to show you, or use a registered ready product.</p>"""),
("prevent", "Prevention in the garden", """
<p>Because treatment after infection is poor, most of the effort belongs before the rains. Keep the crown free of dead material, dry leaf bases and debris where water can collect. Control the rhinoceros beetle, because its wounds open the way for the pathogen (the neem cake and sand axil fill is covered in the CPCRI manual). Keep drains open so water does not stand around the base of the palm, and avoid dense planting that keeps the garden damp and shaded.</p>
<p>Balanced nutrition helps general palm health. The <a href='/coconut-fertilizer/'>fertilizer guide</a> gives the institutional doses. No source reviewed for this page shows that a fertilizer or biostimulant prevents bud rot, so do not treat any nutrient product as a substitute for the crown treatment above.</p>"""),
("steps", "What to do when you find a suspect palm", """
""" + steps([
    ("Confirm", "Look at the spindle and smell the base. If in doubt, photograph it and send it to your KVK or the CPCRI station."),
    ("Remove the rot", "Cut away and burn the rotted spindle and affected tissue. Do not leave it lying in the basin."),
    ("Treat the crown", "Apply the Bordeaux mixture or the Trichoderma cakes as in the table, or a registered fungicide as per its label."),
    ("Protect neighbours", "Treat the surrounding palms before the rains, because spores spread by rain splash and wind."),
    ("Decide on the palm", "If the growing point is gone, the palm will not recover. Ask the department about removal and replanting support under CDB schemes."),
]) ),
("lookalikes", "Look-alikes that are not bud rot", """
""" + cards([
    ("Pest", "Rhinoceros beetle", "V-shaped cuts across fronds and chewed fibre in the crown. Damage is mechanical, though it can invite rot."),
    ("Pest", "Red palm weevil", "Oozing brown liquid and chewed fibres from the trunk or crown. See <a href='/red-palm-weevil/'>red palm weevil</a>."),
    ("Disease", "Leaf rot", "Water-soaked rot of the spindle leading to fan-like tearing of leaves, mainly on root (wilt) affected palms."),
    ("Nutrient", "Boron deficiency", "Crowded, hooked or choked young leaves without a foul smell. See <a href='/slow-growth/'>slow growth</a>."),
]) ),
("mistakes", "Common mistakes", """
<p>The most common mistake is waiting. By the time the entire crown has dropped, the growing point is gone and no spray will help. The second is treating one palm and ignoring its neighbours. The third is spraying a banned or unregistered chemical because an older guide or a shop recommended it. Fourth, farmers sometimes cut away rotted tissue and leave it in the garden, which keeps the source of infection nearby.</p>"""),
]
FAQ = [
    ("What is bud rot of coconut?", "It is a fatal disease caused by Phytophthora palmivora that rots the central growing bud of the palm."),
    ("How do I know my coconut has bud rot?", "The spindle leaf turns yellow, droops and pulls out easily, and its base is wet, rotten and foul smelling."),
    ("Can a palm with bud rot be saved?", "If the growing point is destroyed the palm dies. Treatment is meant to protect healthy crowns and stop spread. Early detection gives the best chance."),
    ("What is the Bordeaux mixture dose for bud rot?", "The ICAR-CPCRI and CDB manual advises about 300 ml of 1% Bordeaux mixture poured into the spindle area in May to June and again after 45 days."),
    ("Is there a biological control for bud rot?", "The manual lists two Trichoderma harzianum (CPTD 28) cakes placed in the crown every two months."),
    ("Which fungicide is registered for coconut bud rot?", "In the CIB&amp;RC list of 30 September 2026, Copper oxychloride 50% WP is registered for coconut. Follow the current label."),
    ("When is bud rot most common?", "In the wet monsoon season, when humidity is high and rain splash spreads spores."),
    ("Does fertilizer prevent bud rot?", "No source reviewed here shows that. Balanced nutrition supports general health but does not replace the crown treatment."),
]
PAS = ["coconut bud rot treatment", "coconut bud rot symptoms", "coconut crown rot", "coconut spindle rotting", "bordeaux mixture for coconut", "coconut kuruthu azhukal", "bud rot of coconut pdf", "trichoderma for coconut", "coconut leaf rot treatment"]
RELATED = [("/red-palm-weevil/", "Red palm weevil", "A fatal borer with different signs."),
           ("/pests-and-diseases/", "Pest and disease clinic", "Start from the symptom."),
           ("/root-wilt/", "Root (wilt) disease", "A phytoplasma disease with no cure.")]
SOURCES = ["ICAR-CPCRI and Coconut Development Board (2020). Cultivation Practices for Coconut.",
           "CIB&amp;RC / DPPQ&amp;S. Fungicide Major Uses of Pesticides list, as on 30 September 2026.",
           "TNAU Agritech Portal. Coconut disease management."]
