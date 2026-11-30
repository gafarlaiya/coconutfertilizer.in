from article import table, callout, steps, checks, cards

PATH = "/eriophyid-mite/"
KICKER = "Pest guide"
H1 = "Coconut Eriophyid Mite: Nut Damage, Prevention and Registered Options"
TITLE = "Coconut Eriophyid Mite: Symptoms and Control | CoconutFertilizer.in"
DESC = "How to recognise coconut eriophyid mite damage (brown warts, fissures, button shedding) and the ICAR-CPCRI management: clean crown, neem cake, Hirsutella and registered Fenpyroximate."
HERO = ("Young coconut nuts showing triangular brown patches and warts under the perianth", "Close-up of the perianth patch, then a split, distorted older nut.")
QUICK = ("Eriophyid mite (Aceria guerreronis) is a microscopic mite that feeds under the perianth (the leafy cap) of young nuts. Signs are pale then brown triangular patches, warts and fissures, small distorted nuts and shedding of buttons. "
         "The CPCRI package is cultural and biological: keep the crown clean, apply 5 kg neem cake per palm with summer irrigation, use Hirsutella thompsonii (20 g per litre, three times a year) and a 2% neem-garlic-soap or 1% azadirachtin spray. "
         "Fenpyroximate 5% EC is registered for coconut in the 2026 CIB&amp;RC list; follow its label. Dicofol is banned.")

SECTIONS = [
("what", "What the mite does", """
<p>The coconut eriophyid mite is too small to see without a hand lens or microscope. It lives in colonies under the perianth of buttons and young nuts, feeding on the soft tissue beneath. As the nut grows, the damaged area becomes a brown, rough patch, which cracks and distorts the nut. Heavily attacked nuts are small, have less kernel and copra, and may fall in the button stage, which is why the pest is discussed alongside <a href='/fruit-dropping/'>fruit dropping</a> and <a href='/small-nuts/'>small nuts</a>.</p>
<p>The mite spreads by wind and by moving on the nuts, bunch to bunch. Newly arrived infestations can build up in dry weather, so the damage is often noticed as a sudden change in the appearance of nuts.</p>"""),
("identify", "How to confirm it", """
""" + checks([
    "Lift the perianth of a button or small nut: a pale, whitish triangular patch beginning at the tip of the perianth is the early sign.",
    "The patch turns brown and develops warts, longitudinal fissures and sometimes oozing.",
    "Older nuts are small, distorted and have a thin kernel.",
    "Buttons fall in large numbers, but cutting a fallen button shows the cause (see the button dissection test).",
]) + """
<p>A hand lens helps. Compare buttons on the same bunch, because other causes of button fall do not leave this patch under the perianth.</p>"""),
("manage", "What the sources recommend", """
""" + table(["Method", "Detail in the ICAR-CPCRI and CDB manual"], [
    ["Clean crown", "Remove and burn infested nuts and dried spathes; keep the crown tidy."],
    ["Neem cake and water", "Apply about 5 kg neem cake per palm with adequate irrigation in the summer."],
    ["Biological control", "Hirsutella thompsonii at about 20 g per litre of water, sprayed three times a year."],
    ["Botanical spray", "2% neem-garlic-soap emulsion, or azadirachtin 1% at 4 ml per litre."],
    ["Tolerant material", "Varieties such as Kalpa Haritha and Chowghat Orange Dwarf are named as tolerant."],
    ["Registered chemical", "Fenpyroximate 5% EC is registered for coconut (about 0.50 g a.i. per tree by root feeding, or 0.056 to 0.075 g a.i. per tree as spray), as per the current label."],
]) + callout("warn", "Dicofol is banned", "Dicofol, used in older manuals, is banned. Do not use it. Follow only the current registered label, and ask your KVK which product and method is permitted in your state.") + """
<p>Spraying a tall palm is difficult and risky, which is why many farmers use root feeding or climber services. The CDB supports climber training and insurance (Kera Suraksha), so check the schemes in your state.</p>"""),
("others", "Other crown and leaf pests in the same registration list", """
<p>The CIB&amp;RC lists used for this site show the same pattern for several coconut pests: cultural and biological control first, and few chemicals registered. The table gives the position for pests farmers often confuse with the mite.</p>
""" + table(["Pest", "Sign", "Management in the manual", "Registration note (as on 30 September 2026)"], [
    ["Black-headed caterpillar", "Galleries on the lower surface of leaflets, scorched look (February to May)", "Prune and burn 2 to 3 outer fronds; release Goniozus nephantidis, Bracon brevicornis and Cardiastethus exiguus", "Dichlorvos banned; Monocrotophos cancelled; Malathion, Quinalphos and Spinosad not registered for coconut"],
    ["Mealybugs and scales", "Pinkish wax colonies on buttons and spindle; yellow scales under leaflets", "Control ants, burn dried spathes, 2% neem-garlic or fish oil rosin soap", "Quinalphos not registered for coconut"],
    ["Whiteflies", "Spiral egg rings and black sooty mould", "Pesticide holiday, yellow sticky traps, conserve Encarsia guadeloupae", "Isaria fumosorosea 5% SC registered, as per label. See the <a href='/whitefly/'>whitefly guide</a>"],
]) + """
<p>If you see damage that does not match the nut patch described above, identify it before you act. A wrong diagnosis leads to the wrong spray.</p>"""),
("steps", "A simple plan", """
""" + steps([
    ("Inspect buttons", "Look under the perianth of young nuts on a few palms in each plot."),
    ("Clean the crown", "Remove and burn badly infested nuts and dry spathes."),
    ("Apply neem cake and water", "5 kg per palm and summer irrigation."),
    ("Use the biological or botanical spray", "Hirsutella or neem-based sprays on the bunches, repeated as the manual says."),
    ("Consider the registered product", "If you use Fenpyroximate, use only the labelled dose and method."),
    ("Replant with tolerant material", "When replacing palms, ask for varieties named as tolerant."),
]) ),
("lookalikes", "Look-alikes", """
""" + cards([
    ("Nutrient", "Boron deficiency", "Small, malformed nuts and choked crowns but no patch under the perianth. See <a href='/small-nuts/'>small nuts</a>."),
    ("Pest", "Coreid bug", "Button fall and nut damage from sucking bugs."),
    ("Disease", "Mahali (Phytophthora)", "Shedding with a rotten base and dark patches."),
    ("Water", "Drought stress", "Button fall in the dry season without a patch under the perianth."),
]) ),
("mistakes", "Common mistakes", """
<p>The first mistake is treating button fall as a nutrient problem without looking at the nut. The second is spraying only the leaves, when the mite sits under the perianth on the bunch. The third is using an old recommendation that includes a banned chemical. The fourth is trying a single spray and expecting a lasting result; the manual describes repeated biological sprays through the year together with crown cleaning.</p>"""),
]
FAQ = [
    ("What is coconut eriophyid mite?", "A microscopic mite, Aceria guerreronis, that feeds under the perianth of young nuts and causes brown patches, warts and fissures."),
    ("How do I treat eriophyid mite on coconut?", "ICAR-CPCRI advises crown cleaning, 5 kg neem cake with irrigation, Hirsutella thompsonii and neem-based sprays. Fenpyroximate 5% EC is registered, as per the current label."),
    ("Is Fenpyroximate registered for coconut mite?", "Yes, in the CIB&amp;RC list of 30 September 2026. Follow the current label."),
    ("Is Dicofol allowed on coconut?", "No. It is banned."),
    ("Which coconut varieties are tolerant to mite?", "The manual names Kalpa Haritha and Chowghat Orange Dwarf as tolerant."),
    ("How much Hirsutella thompsonii should I use?", "About 20 g per litre of water, three times a year, per the manual."),
    ("Does the mite cause button shedding?", "It can, along with other causes. Check under the perianth for the brown patch."),
    ("Can I see the mite?", "Not with the naked eye. Use a hand lens, and look at the damage patch."),
]
PAS = ["coconut mite control", "coconut eriophyid mite treatment", "coconut nut mite damage", "mandari coconut", "fenpyroximate coconut", "hirsutella thompsonii coconut", "coconut nuts with brown patches", "azadirachtin for coconut mite"]
RELATED = [("/fruit-dropping/", "Fruit dropping", "When buttons and nuts fall."),
           ("/small-nuts/", "Small nuts", "Poor nut size and its causes."),
           ("/whitefly/", "Whitefly", "Another leaf-side pest.")]
SOURCES = ["ICAR-CPCRI and Coconut Development Board (2020). Cultivation Practices for Coconut.",
           "CIB&amp;RC / DPPQ&amp;S. Insecticide Major Uses of Pesticides list, as on 30 September 2026, and list of banned, refused and restricted pesticides (31 July 2026).",
           "TNAU Agritech Portal. Coconut pest management."]
