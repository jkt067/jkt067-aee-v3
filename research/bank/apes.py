"""AP Environmental Science."""
from _q import maker

SUBJECT = "ap_environmental_science"
UNITS = {1: "The Living World: Ecosystems", 2: "The Living World: Biodiversity", 3: "Populations", 4: "Earth Systems and Resources",
         5: "Land and Water Use", 6: "Energy Resources and Consumption", 7: "Atmospheric Pollution", 8: "Aquatic and Terrestrial Pollution",
         9: "Global Change"}
QUESTIONS = []
Q = maker(QUESTIONS)

Q("es_101", 1, "easy", "Which process moves carbon from the atmosphere into living things?", ["Photosynthesis", "Respiration", "Combustion", "Decomposition"], "A",
  "Plants take in CO₂ and build it into sugars.", {"B": "Respiration releases CO₂.", "C": "Burning releases CO₂.", "D": "Decomposition releases CO₂."})
Q("es_102", 1, "medium", "Which step of the nitrogen cycle turns N₂ gas into ammonia?", ["Nitrogen fixation", "Nitrification", "Denitrification", "Assimilation"], "A",
  "Bacteria (often in legume roots) and lightning fix N₂ into forms living things can use.",
  {"B": "Nitrification turns ammonia into nitrites and nitrates.", "C": "Denitrification returns N₂ to the air.", "D": "Assimilation is uptake by organisms."})
Q("es_103", 1, "medium", "Why does the phosphorus cycle move slowly?", ["It has no major gas phase; it cycles mostly through rock and sediment",
  "Phosphorus is a gas", "Plants don't need phosphorus", "It cycles only through the atmosphere"], "A",
  "Phosphorus is released by weathering rock, which takes a long time.", {"B": "It has no significant gas form.",
  "C": "It's essential (DNA, ATP).", "D": "It barely enters the atmosphere."})
Q("es_104", 1, "medium", "Which biome has the highest net primary productivity per area on land?", ["Tropical rainforest", "Desert", "Tundra", "Boreal forest"], "A",
  "Warmth, rain, and year-round sun let plants grow fast.", {"B": "Too dry.", "C": "Too cold, short season.", "D": "Cold and a shorter season."})
Q("es_105", 1, "hard", "Gross primary productivity is 1,000 kcal/m²/yr and plants use 400 for respiration. What is net primary productivity?", ["600 kcal/m²/yr",
  "1,400 kcal/m²/yr", "400 kcal/m²/yr", "2.5 kcal/m²/yr"], "A",
  "NPP = GPP − respiration = 1,000 − 400 = 600.", {"B": "Subtract respiration.", "C": "That's respiration.", "D": "That's GPP/respiration."},
  check="1000-400")

Q("es_201", 2, "easy", "What makes up biodiversity?", ["Genetic, species, and ecosystem diversity", "Only the number of species",
  "Only the number of individuals", "Only plant variety"], "A",
  "Biodiversity covers variety at all three levels.", {"B": "That's only one level.", "C": "That's abundance.", "D": "It includes all life."})
Q("es_202", 2, "medium", "Why are small, isolated populations at greater risk of extinction?", ["Low genetic diversity makes them less able to adapt",
  "They reproduce faster", "They have more predators by definition", "They can't use resources"], "A",
  "Inbreeding and drift reduce variation, so a disease or change can wipe them out.",
  {"B": "Size doesn't speed reproduction.", "C": "Not necessarily.", "D": "That's not the issue."})
Q("es_203", 2, "medium", "According to island biogeography, which island has the most species?", ["A large island close to the mainland",
  "A small island far from the mainland", "A small island close to the mainland", "A large island far from the mainland"], "A",
  "Large islands have more habitat and lower extinction; close islands get more colonists.",
  {"B": "Small and far: fewest species.", "C": "Smaller means more extinction.", "D": "Far means fewer colonists."})
Q("es_204", 2, "medium", "After a forest fire, grasses and shrubs grow back on existing soil. What is this?", ["Secondary succession",
  "Primary succession", "Eutrophication", "Desertification"], "A",
  "Succession on soil left behind after a disturbance is secondary.", {"B": "Primary starts on bare rock with no soil.",
  "C": "That's nutrient pollution in water.", "D": "That's land turning to desert."})
Q("es_205", 2, "hard", "Which is a regulating ecosystem service?", ["Wetlands filtering pollutants from water", "Timber harvested for lumber",
  "Fish caught for food", "Hiking trails used for recreation"], "A",
  "Regulating services control environmental conditions, like water purification and flood control.",
  {"B": "That's a provisioning service.", "C": "That's a provisioning service.", "D": "That's a cultural service."})

Q("es_301", 3, "easy", "What kind of species has many offspring, little parental care, and short lives?", ["r-selected", "K-selected", "Keystone", "Indicator"], "A",
  "r-strategists reproduce fast and do well in unstable environments.", {"B": "K-strategists have few offspring and lots of care.",
  "C": "Keystone describes ecological role.", "D": "Indicator species show environmental health."})
Q("es_302", 3, "medium", "A population grows at 2% per year. Using the rule of 70, about how long until it doubles?", ["35 years", "140 years", "2 years", "50 years"], "A",
  "Doubling time ≈ 70/2 = 35 years.", {"B": "That multiplies.", "C": "That's the rate itself.", "D": "Use 70, not 100."},
  check="70/2")
Q("es_303", 3, "medium", "A country's age-structure diagram is wide at the bottom like a pyramid. What does that predict?", ["Rapid population growth",
  "Population decline", "Stable population", "An aging population"], "A",
  "Many young people will soon have children.", {"B": "Decline shows a narrow base.", "C": "Stable looks like a column.",
  "D": "Aging shows a wide top."})
Q("es_304", 3, "medium", "What is the demographic transition's final stage typically like?", ["Low birth and death rates", "High birth and death rates",
  "High birth, falling death rates", "Rising birth rates"], "A",
  "Industrialized countries end with low birth and death rates and slow growth.", {"B": "That's the first stage.",
  "C": "That's stage 2, the fastest growth.", "D": "Birth rates fall in later stages."})
Q("es_305", 3, "hard", "Birth rate 20 per 1,000, death rate 8 per 1,000, no migration. What is the growth rate?", ["1.2%", "12%", "2.8%", "0.12%"], "A",
  "(20 − 8)/1,000 = 12 per 1,000 = 1.2%.", {"B": "Divide by 1,000: 12/1,000 is 1.2%.", "C": "Subtract, don't add.", "D": "12 per 1,000 is 1.2 per 100."},
  check="100*(20-8)/1000")

Q("es_401", 4, "easy", "What happens at a divergent plate boundary?", ["Plates move apart and new crust forms", "Plates collide forming mountains",
  "Plates slide past each other", "One plate sinks under another"], "A",
  "Magma rises where plates separate, as at mid-ocean ridges.", {"B": "That's convergent (continent–continent).",
  "C": "That's transform.", "D": "That's subduction at a convergent boundary."})
Q("es_402", 4, "medium", "Which soil type holds the most water but drains poorly?", ["Clay", "Sand", "Gravel", "Silt-free loam"], "A",
  "Tiny clay particles have small pores that hold water tightly.", {"B": "Sand drains fast.", "C": "Gravel drains fastest.",
  "D": "Loam balances drainage and water-holding."})
Q("es_403", 4, "medium", "Why is the equator warmer than the poles?", ["Sunlight hits it more directly, spreading over less area",
  "It's closer to the Sun", "It has more greenhouse gases", "It has more ocean"], "A",
  "Direct rays deliver more energy per square meter.", {"B": "Distance to the Sun barely differs.",
  "C": "Greenhouse gases are well mixed.", "D": "That's not the main reason."})
Q("es_404", 4, "medium", "What causes the rain shadow on the downwind side of mountains?", ["Air loses moisture rising over the mountains, then descends dry",
  "Mountains block sunlight", "Wind stops at mountains", "Mountains create clouds downwind"], "A",
  "Rising air cools and rains on the windward side; sinking air warms and dries.", {"B": "It's about moisture, not light.",
  "C": "Air keeps moving.", "D": "Clouds form on the windward side."})
Q("es_405", 4, "hard", "What happens during El Niño?", ["Trade winds weaken and warm water spreads east across the Pacific",
  "Trade winds strengthen and upwelling increases off South America", "The jet stream stops", "Ocean currents reverse worldwide"], "A",
  "Weaker trade winds let warm water slosh east, cutting upwelling off Peru.", {"B": "That's La Niña.",
  "C": "It changes the jet stream's path, but doesn't stop it.", "D": "The effect is mainly in the Pacific."})

Q("es_501", 5, "easy", "What is the tragedy of the commons?", ["Shared resources get overused because each user gains from using more",
  "Private land is overused", "Governments overuse resources", "Resources renew too quickly"], "A",
  "Each user captures the benefit of using more while the cost is shared by all.", {"B": "Owners have reasons to protect private land.",
  "C": "It's about individual users.", "D": "It's about overuse."})
Q("es_502", 5, "medium", "Which irrigation method wastes the least water?", ["Drip irrigation", "Flood irrigation", "Furrow irrigation", "Spray irrigation"], "A",
  "Drip lines put water right at the roots, about 95% efficient.", {"B": "Lots lost to runoff and evaporation.",
  "C": "Loses water to runoff and evaporation.", "D": "Loses some to evaporation."})
Q("es_503", 5, "medium", "What is a main problem with monoculture farming?", ["Low genetic diversity makes crops vulnerable to pests and disease",
  "It uses too little land", "It increases biodiversity", "It needs no fertilizer"], "A",
  "One crop variety can be wiped out by a single pest.", {"B": "It often uses large areas.", "C": "It reduces biodiversity.",
  "D": "It often needs heavy fertilizer."})
Q("es_504", 5, "medium", "What is overgrazing most likely to cause?", ["Soil erosion and desertification", "More plant growth", "Higher soil fertility", "More wetlands"], "A",
  "Removing plant cover leaves soil exposed to wind and water.", {"B": "Plants are eaten faster than they grow.",
  "C": "Topsoil is lost.", "D": "It dries land out."})
Q("es_505", 5, "hard", "What is the maximum sustainable yield in fishing?", ["The largest catch that can be taken without reducing the population over time",
  "The most fish caught in one year", "Catching all adult fish", "The population's carrying capacity"], "A",
  "It's the catch that matches the population's growth, often near K/2.", {"B": "That might crash the population.",
  "C": "That removes the breeders.", "D": "K is the population size, not the catch."})

Q("es_601", 6, "easy", "Which energy source is nonrenewable?", ["Natural gas", "Solar", "Wind", "Hydroelectric"], "A",
  "Fossil fuels form over millions of years.", {"B": "Renewable.", "C": "Renewable.", "D": "Renewable."})
Q("es_602", 6, "medium", "In a coal power plant, what does burning the coal directly do?", ["Heats water into steam that turns a turbine",
  "Spins the generator directly", "Makes electricity in a battery", "Splits atoms"], "A",
  "Chemical energy → heat → steam → turbine → generator.", {"B": "Steam spins the turbine.", "C": "No battery is involved.",
  "D": "That's nuclear fission."})
Q("es_603", 6, "medium", "A 60 W bulb runs 5 hours a day for 30 days. How much energy does it use?", ["9 kWh", "9,000 kWh", "1.8 kWh", "300 kWh"], "A",
  "60 W × 5 h × 30 = 9,000 Wh = 9 kWh.", {"B": "Convert Wh to kWh: divide by 1,000.", "C": "Multiply by all 30 days.",
  "D": "Multiply by 60 W too."},
  check="60*5*30/1000")
Q("es_604", 6, "medium", "What is a major drawback of nuclear power?", ["Radioactive waste that stays dangerous for thousands of years",
  "It produces lots of CO₂ during operation", "It works only when windy", "It uses fossil fuels"], "A",
  "Spent fuel must be stored safely for a very long time.", {"B": "Operation emits almost no CO₂.",
  "C": "That's wind.", "D": "It uses uranium."})
Q("es_605", 6, "hard", "What is a drawback of large hydroelectric dams?", ["They block fish migration and flood upstream habitats",
  "They release lots of CO₂ when running", "They work only at night", "They need coal"], "A",
  "Reservoirs flood land and dams stop salmon and others from reaching breeding grounds.", {"B": "Running them emits little CO₂.",
  "C": "They run day and night.", "D": "They use flowing water."})

Q("es_701", 7, "easy", "Which is a secondary pollutant?", ["Ground-level ozone", "Carbon monoxide", "Sulfur dioxide", "Particulate soot from a smokestack"], "A",
  "Ozone forms in the air when NOₓ and VOCs react in sunlight.", {"B": "Emitted directly.", "C": "Emitted directly.", "D": "Emitted directly."})
Q("es_702", 7, "medium", "What causes acid rain?", ["SO₂ and NOₓ reacting with water in the air", "Too much CO", "Ozone depletion", "Methane leaks"], "A",
  "They form sulfuric and nitric acids that fall as precipitation.", {"B": "CO doesn't form strong acids.",
  "C": "That's a different problem.", "D": "Methane is a greenhouse gas."})
Q("es_703", 7, "medium", "What is a thermal inversion?", ["A warm air layer traps cooler air and pollution near the ground",
  "Air temperature drops with height normally", "Ozone heats the stratosphere", "Wind reverses direction"], "A",
  "Normally warm air rises; under an inversion, pollution can't escape upward.", {"B": "That's normal, not an inversion.",
  "C": "That's the stratosphere's normal structure.", "D": "That's not it."})
Q("es_704", 7, "medium", "What does a catalytic converter in a car reduce?", ["CO, NOₓ, and unburned hydrocarbons", "CO₂", "Lead", "Noise"], "A",
  "It converts them to CO₂, N₂, and water.", {"B": "It actually produces CO₂.", "C": "Lead was removed from gasoline.", "D": "It's not a muffler."})
Q("es_705", 7, "hard", "Which indoor pollutant is a radioactive gas that seeps from soil into basements?", ["Radon", "Carbon monoxide", "Asbestos", "Formaldehyde"], "A",
  "Radon comes from uranium decay in rock and is a major cause of lung cancer.", {"B": "From combustion, not soil; not radioactive.",
  "C": "A fiber, not a gas.", "D": "From furniture and glue."})

Q("es_801", 8, "easy", "Fertilizer runoff causes algae blooms that use up oxygen in a lake. What is this?", ["Eutrophication", "Biomagnification",
  "Thermal pollution", "Acid deposition"], "A",
  "Excess nutrients fuel algae; decomposing algae use up oxygen.", {"B": "That's toxins building up in food chains.",
  "C": "That's warm water discharge.", "D": "That's acid rain."})
Q("es_802", 8, "medium", "Why do eagles have more DDT in their bodies than the fish they eat?", ["Biomagnification up the food chain",
  "Eagles make DDT", "DDT breaks down in fish", "Eagles drink more water"], "A",
  "Fat-soluble toxins concentrate at each higher trophic level.", {"B": "DDT is a human-made pesticide.",
  "C": "It persists; that's the problem.", "D": "Most comes from their food."})
Q("es_803", 8, "medium", "What does a high biochemical oxygen demand (BOD) in a river indicate?", ["Lots of organic waste being decomposed",
  "Very clean water", "Low temperature", "High dissolved oxygen"], "A",
  "Decomposers use oxygen breaking down waste, so high BOD means pollution.", {"B": "Clean water has low BOD.",
  "C": "Not directly.", "D": "High BOD lowers dissolved oxygen."})
Q("es_804", 8, "medium", "In a wastewater plant, what does secondary treatment do?", ["Uses bacteria to break down organic matter",
  "Screens out large objects", "Removes nitrogen with chemicals only", "Adds chlorine to drinking water"], "A",
  "Aerobic bacteria digest dissolved organic waste.", {"B": "That's primary treatment.", "C": "That's tertiary treatment.",
  "D": "Disinfection is the last step."})
Q("es_805", 8, "hard", "A chemical's LD₅₀ is 50 mg/kg. What does that mean?", ["A dose of 50 mg per kg body mass kills half the test population",
  "50% of people are allergic", "It's safe below 50 mg total", "It kills everyone at 50 mg/kg"], "A",
  "LD₅₀ is the lethal dose for 50% of the test group.", {"B": "It's about death, not allergy.",
  "C": "It's per kg of body mass.", "D": "Half, not all."})

Q("es_901", 9, "easy", "Which gas is the largest human contributor to the greenhouse effect?", ["Carbon dioxide", "Ozone", "Nitrogen", "Oxygen"], "A",
  "CO₂ from burning fossil fuels is the biggest driver.", {"B": "A smaller contributor.", "C": "N₂ isn't a greenhouse gas.",
  "D": "O₂ isn't a greenhouse gas."})
Q("es_902", 9, "medium", "What has most damaged the stratospheric ozone layer?", ["CFCs releasing chlorine", "CO₂", "Methane", "Sulfur dioxide"], "A",
  "Chlorine from CFCs breaks ozone apart; the Montreal Protocol phased them out.", {"B": "CO₂ drives warming, not ozone loss.",
  "C": "Methane is a greenhouse gas.", "D": "SO₂ causes acid rain."})
Q("es_903", 9, "medium", "Why does melting Arctic sea ice speed up warming?", ["Dark water absorbs more sunlight than white ice (lower albedo)",
  "Ice releases CO₂ as it melts", "It raises sea level", "It cools the oceans"], "A",
  "Less reflection means more absorption: a positive feedback.", {"B": "Sea ice doesn't hold much CO₂.",
  "C": "Floating ice barely changes sea level.", "D": "It warms them."})
Q("es_904", 9, "medium", "What causes ocean acidification?", ["Oceans absorbing CO₂, forming carbonic acid", "Acid rain alone", "Oil spills", "Melting ice"], "A",
  "CO₂ + H₂O → H₂CO₃, which lowers pH and harms shell-building organisms.", {"B": "A small effect compared with CO₂ absorption.",
  "C": "Spills are local.", "D": "Melting doesn't acidify."})
Q("es_905", 9, "hard", "An invasive species thrives in a new area. Why is it usually so successful?", ["It has no natural predators or diseases there",
  "It's always larger than native species", "It reproduces slowly", "Native species help it"], "A",
  "Without the checks from its home range, it can outcompete natives.", {"B": "Size isn't the reason.",
  "C": "Invasives usually reproduce fast.", "D": "Natives usually suffer."})
