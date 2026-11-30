from article import table, callout, steps, checks, cards

PATH = "/red-palm-weevil/"
KICKER = "Pest guide"
H1 = "Red Palm Weevil in Coconut: Early Signs, Traps and Official Management"
TITLE = "Red Palm Weevil in Coconut: Signs and Control | CoconutFertilizer.in"
DESC = "How to spot red palm weevil in coconut early, why it is fatal to young palms, and the ICAR-CPCRI IPM: pheromone traps, frond cutting, Steinernema and banned chemicals to avoid."
HERO = ("Coconut trunk with brown ooze and chewed fibre at the base of a frond", "Close-up of ooze and fibres, and a weevil grub cut from the trunk.")
QUICK = ("Red palm weevil (Rhynchophorus ferrugineus) is a fatal borer, mostly of palms under about 20 years. Look for brown, foul-smelling ooze from the trunk or crown, chewed fibres, a gnawing sound and a crown that topples. "
         "ICAR-CPCRI IPM: cut fronds about 120 cm from the trunk and apply coal tar to the cut, hang one pheromone trap per hectare with fruit and yeast bait, and use Steinernema nematode capsules in leaf axils. "
         "Carbaryl and Dichlorvos are banned, Monocrotophos 36% SL is cancelled, and Imidacloprid and Fipronil are not registered for coconut.")

SECTIONS = [
("what", "The pest and why it hides", """
<p>The adult red palm weevil is a reddish-brown beetle with a long snout. The damage is done by the grubs, which tunnel inside the soft tissue of the trunk or the crown. Because the feeding is inside, a palm can be badly damaged before anything shows from outside. By the time the crown droops or the stem breaks, the palm is usually lost.</p>
<p>Adults are attracted to wounds. Cut frond bases, injuries from climbing and wounds left by the rhinoceros beetle are all points where egg-laying females can enter. That is the reason the official advice gives such attention to how fronds are cut.</p>"""),
("identify", "Early signs to check for", """
""" + checks([
    "A brown, viscous liquid oozing from holes in the trunk or the base of a frond, often with a sour smell.",
    "Chewed, fibrous material pushed out near the holes.",
    "A faint gnawing or crackling sound when you put your ear to the trunk of a badly infested palm.",
    "Central leaves of the crown drying, yellowing or drooping, in the later stage the crown toppling.",
    "Adult weevils or empty pupal cocoons made from fibre at the base of fronds.",
]) + """
<p>Check palms regularly, especially those with wounds. Catching a palm at the ooze stage gives a chance to act before the damage is deep.</p>"""),
("ipm", "ICAR-CPCRI integrated management", """
""" + table(["Measure", "What the source says"], [
    ["Frond cutting", "Cut green fronds at about 120 cm from the trunk, not flush, and apply coal tar to the cut surface to deter egg laying."],
    ["Pheromone trap", "Use one trap per hectare, baited with the aggregation pheromone plus fruit and yeast bait, and check and refresh it regularly."],
    ["Biological control", "Steinernema species (entomopathogenic nematodes) as capsules placed in leaf axils (CDB Indian Coconut Journal, 2023)."],
    ["Sanitation", "Remove and burn dead, infested palms so grubs do not complete their cycle."],
    ["Avoid wounds", "Avoid injury to the trunk and frond bases during climbing and harvesting."],
]) + callout("warn", "Chemical status (CIB&amp;RC, 30 September 2026)", "Carbaryl and Dichlorvos are banned. Monocrotophos 36% SL is cancelled. Imidacloprid and Fipronil are not registered for coconut in the list used for this page. Older manuals still mention some of these. Do not use them. Ask your KVK what is currently registered.") + """
<p>The sources reviewed do not give a safe, registered treatment for a palm whose crown is already collapsed. Where the palm can no longer be saved, felling and burning it protects the rest of the garden.</p>"""),
("beetle", "Control the rhinoceros beetle too", """
<p>The rhinoceros beetle (<i>Oryctes rhinoceros</i>) is a separate pest, but it matters here because its wounds in the crown and frond bases invite both the red palm weevil and bud rot. The ICAR-CPCRI package for the beetle is practical and low cost. Destroy rotting stumps, manure heaps and other breeding material and hook out grubs and adults you find. Fill the leaf axils of the top few fronds with 250 g neem cake mixed with 250 g sand in May, September and December. Treat manure pits with the fungus <i>Metarhizium anisopliae</i> at the dose in the manual, release beetles infected with the Oryctes virus where an agency supplies them, and set one pheromone trap per hectare.</p>
<p>Chemical status is the same story as for the weevil: lindane and carbaryl are banned, and chlorantraniliprole, fipronil and carbosulfan do not appear as registered for coconut in the 2026 list. Cultural and biological control is therefore the main route for both beetles.</p>"""),
("steps", "What to do this week", """
""" + steps([
    ("Walk the garden", "Check every palm for ooze, fibres and crown changes. Mark suspect palms."),
    ("Change how you cut fronds", "Cut at about 120 cm and tar the cut. Stop flush cutting."),
    ("Set a trap", "Hang one pheromone trap per hectare with bait and keep it fresh."),
    ("Ask for help on suspect palms", "Photograph the ooze and call your KVK or CDB officer before attempting any treatment."),
    ("Burn the lost palms", "Fell and burn palms that cannot recover so grubs do not emerge."),
]) ),
("lookalikes", "Look-alikes", """
""" + cards([
    ("Pest", "Rhinoceros beetle", "V-shaped cuts across fronds and chewed fibre in the crown; the beetle damages leaves, not the trunk interior."),
    ("Disease", "Stem bleeding", "Reddish-brown ooze from cracks in the trunk with dark internal tissue, caused by a fungus, not a grub."),
    ("Disease", "Bud rot", "Spindle yellows and pulls out with a foul smell. See <a href='/bud-rot/'>bud rot</a>."),
    ("Disease", "Ganoderma", "Basal bleeding with bracket-shaped growths at the base."),
]) ),
("mistakes", "Common mistakes", """
<p>The common errors are cutting fronds close to the trunk, which leaves a wound that attracts weevils, and spraying whatever insecticide is on the shop shelf. Some of those are banned or cancelled. A second error is ignoring a single oozing palm, since a weevil population can build up unseen and spread to others. A third is leaving dead palms standing, which allows the next generation to emerge.</p>"""),
]
FAQ = [
    ("What does red palm weevil damage look like in coconut?", "Brown ooze, chewed fibres, a gnawing sound, drying of central leaves and eventually a toppling crown."),
    ("How do I control red palm weevil in coconut?", "The ICAR-CPCRI IPM uses cutting fronds at about 120 cm, coal tar on cuts, one pheromone trap per hectare and Steinernema capsules."),
    ("How many pheromone traps per acre?", "The source gives one trap per hectare, which is roughly one per 2.5 acres."),
    ("Which insecticides are banned for red palm weevil?", "Carbaryl and Dichlorvos are banned, and Monocrotophos 36% SL is cancelled in the CIB&amp;RC lists used here."),
    ("Is Imidacloprid registered for coconut red palm weevil?", "Not in the CIB&amp;RC list used for this page. Check the current label and your KVK."),
    ("Which palms are most at risk?", "The sources describe it as a fatal borer mainly of palms under about 20 years, especially those with wounds."),
    ("Can an infested palm be saved?", "Early cases may be managed under expert advice. A palm with a collapsed crown cannot be saved."),
    ("Is red palm weevil the same as rhinoceros beetle?", "No. They are different beetles, though rhinoceros beetle wounds can invite the weevil."),
]
PAS = ["red palm weevil control", "red palm weevil coconut treatment", "red palm weevil pheromone trap", "chemban chelli coconut", "red palm weevil symptoms", "red palm weevil in coconut tree ooze", "steinernema for red palm weevil", "coconut tree trunk borer"]
RELATED = [("/bud-rot/", "Bud rot", "Another fatal crown problem."),
           ("/pests-and-diseases/", "Pest and disease clinic", "Start from the symptom."),
           ("/eriophyid-mite/", "Eriophyid mite", "Nut damage, different pest.")]
SOURCES = ["ICAR-CPCRI and Coconut Development Board (2020). Cultivation Practices for Coconut.",
           "Coconut Development Board. Indian Coconut Journal, April 2023.",
           "CIB&amp;RC / DPPQ&amp;S. Insecticide Major Uses of Pesticides list, as on 30 September 2026, and list of banned, refused and restricted pesticides (31 July 2026)."]
