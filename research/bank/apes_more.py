"""AP Environmental Science, questions 6–8 per unit."""
from _q import maker

SUBJECT = "ap_environmental_science"
QUESTIONS = []
Q = maker(QUESTIONS)

Q("es_106", 1, "medium", "Water moves from plant leaves into the air. What is this step of the water cycle?", ["Transpiration", "Infiltration", "Condensation", "Runoff"], "A",
  "Plants release water vapor through stomata.", {"B": "Water soaking into soil.", "C": "Vapor turning into droplets.",
  "D": "Water flowing over land."})
Q("es_107", 1, "medium", "How do energy and matter move through ecosystems?", ["Energy flows one way; matter cycles", "Both cycle",
  "Both flow one way", "Matter flows one way; energy cycles"], "A",
  "Energy enters as sunlight and leaves as heat; atoms are reused.",
  {"B": "Energy is lost as heat, so it can't cycle.", "C": "Nutrients are recycled by decomposers.", "D": "That's reversed."})
Q("es_108", 1, "hard", "Which aquatic ecosystem is among the most productive?", ["Estuaries", "The open ocean", "Deep-sea trenches", "Polar seas in winter"], "A",
  "Nutrients from rivers plus shallow, sunlit water make estuaries very productive.",
  {"B": "Large but low in nutrients per area.", "C": "No sunlight for producers.", "D": "Little sunlight in winter."})

Q("es_206", 2, "medium", "What is a species' range of tolerance?", ["The range of conditions in which it can survive", "Its geographic home range",
  "How many predators it can avoid", "The number of offspring it has"], "A",
  "Outside that range, stress rises and survival drops.", {"B": "That's where it lives, not its limits.",
  "C": "Unrelated.", "D": "Unrelated."})
Q("es_207", 2, "medium", "A highway splits a forest into two smaller patches. What is a likely effect?", ["Smaller, more isolated populations and more edge habitat",
  "More biodiversity in each patch", "Larger animal populations", "No change"], "A",
  "Fragmentation shrinks habitat and blocks movement.", {"B": "Smaller patches usually hold fewer species.",
  "C": "Populations get smaller.", "D": "Fragmentation has real effects."})
Q("es_208", 2, "hard", "Many finch species evolved from one ancestor to fill different niches on islands. What is this?", ["Adaptive radiation",
  "Convergent evolution", "Genetic drift only", "Artificial selection"], "A",
  "One lineage spreads into many forms suited to different niches.",
  {"B": "That's unrelated species evolving similar traits.", "C": "Drift is random, not niche-driven.", "D": "That's selection by humans."})

Q("es_306", 3, "medium", "About what total fertility rate keeps a population stable without migration (in developed countries)?", ["About 2.1", "About 1.0", "About 4.0", "About 0.5"], "A",
  "Each couple replaces itself, plus a little for early deaths.",
  {"B": "That would shrink the population.", "C": "That would grow it fast.", "D": "That would shrink it fast."})
Q("es_307", 3, "medium", "Most individuals live long and die old. Which survivorship curve is this?", ["Type I", "Type II", "Type III", "Type IV"], "A",
  "Type I fits humans and many large mammals.", {"B": "Type II has a steady death rate.",
  "C": "Type III has high early death.", "D": "There's no standard Type IV."})
Q("es_308", 3, "hard", "A population of 1,000 grows 5% per year. About how big is it after 2 years?", ["1,103", "1,050", "1,200", "2,000"], "A",
  "1,000 × 1.05² = 1,102.5.", {"B": "That's after 1 year.", "C": "That's 10% per year.", "D": "That's doubling."},
  check="1000*1.05**2")

Q("es_406", 4, "medium", "Which soil horizon is the top layer of decaying organic matter?", ["O horizon", "A horizon", "B horizon", "C horizon"], "A",
  "O is for organic: leaves and humus.", {"B": "Topsoil, mixed minerals and humus.", "C": "Subsoil.", "D": "Weathered parent rock."})
Q("es_407", 4, "medium", "Which atmospheric layer holds the ozone layer?", ["Stratosphere", "Troposphere", "Mesosphere", "Thermosphere"], "A",
  "Ozone there absorbs UV light.", {"B": "Weather happens there.", "C": "Above the ozone layer.", "D": "The highest, hottest layer."})
Q("es_408", 4, "hard", "What is a watershed?", ["All the land that drains into a particular river or lake", "A building that stores water",
  "The water table", "A dam's reservoir"], "A",
  "Pollution anywhere in a watershed can reach its river.", {"B": "Not the ecological term.",
  "C": "That's the top of groundwater.", "D": "That's a body of stored water."})

Q("es_506", 5, "medium", "What is a common effect of clear-cutting a forest?", ["More soil erosion", "More biodiversity right away",
  "Less runoff", "Cooler streams"], "A",
  "Without roots and cover, soil washes away.", {"B": "Habitat is lost.", "C": "Runoff increases.",
  "D": "Streams lose shade and warm up."})
Q("es_507", 5, "medium", "Low-density development spreading out from cities is called:", ["Urban sprawl", "Urban renewal", "Smart growth", "Gentrification"], "A",
  "It increases car use and land consumption.", {"B": "Rebuilding older city areas.", "C": "The opposite approach: compact growth.",
  "D": "Wealthier people moving into poorer areas."})
Q("es_508", 5, "hard", "What is a downside of aquaculture (fish farming)?", ["Waste and disease can spread to wild fish", "It always uses less land than farming",
  "It increases wild fish catch", "It produces no pollution"], "A",
  "Crowded pens concentrate waste, antibiotics, and parasites.",
  {"B": "That's not a downside.", "C": "It doesn't raise wild catch.", "D": "It does pollute."})

Q("es_606", 6, "medium", "A power plant is 30% efficient. How much electrical energy comes from 1,000 J of fuel?", ["300 J", "700 J", "1,000 J", "30 J"], "A",
  "1,000 × 0.30 = 300 J; the rest is lost as heat.", {"B": "That's the energy lost.", "C": "No plant is 100% efficient.",
  "D": "30% of 1,000 is 300."},
  check="1000*0.30")
Q("es_607", 6, "medium", "What is a major concern with hydraulic fracturing (fracking)?", ["Contamination of groundwater", "Ozone layer damage",
  "Noise from wind turbines", "Radioactive waste"], "A",
  "Fracking fluids and methane can leak into water supplies.", {"B": "Fracking isn't linked to ozone depletion.",
  "C": "That's wind power.", "D": "That's nuclear power."})
Q("es_608", 6, "hard", "How do photovoltaic cells make electricity?", ["Sunlight knocks electrons loose, creating a current directly",
  "Sunlight boils water to turn a turbine", "They burn fuel", "They use wind"], "A",
  "PV cells convert light straight to electricity.", {"B": "That's concentrated solar power.",
  "C": "Solar cells burn nothing.", "D": "That's wind power."})

Q("es_706", 7, "medium", "What does photochemical smog need to form?", ["Sunlight, nitrogen oxides, and VOCs", "Cold, wet weather",
  "Only sulfur dioxide", "Only carbon dioxide"], "A",
  "Sunlight drives reactions between NOₓ and VOCs, making ozone.",
  {"B": "It's worse on sunny, warm days.", "C": "SO₂ forms industrial (gray) smog.", "D": "CO₂ doesn't make smog."})
Q("es_707", 7, "medium", "Which US law sets limits on air pollutants?", ["The Clean Air Act", "The Clean Water Act", "The Endangered Species Act", "CERCLA (Superfund)"], "A",
  "It regulates criteria pollutants like ozone and particulates.",
  {"B": "That's for water.", "C": "That protects species.", "D": "That cleans up hazardous waste sites."})
Q("es_708", 7, "hard", "What does an electrostatic precipitator remove from smokestack exhaust?", ["Particulate matter", "Carbon dioxide", "Methane", "Water vapor"], "A",
  "Charged plates attract and collect particles.",
  {"B": "It doesn't capture CO₂.", "C": "Methane is a gas it doesn't catch.", "D": "That's not a pollutant target."})

Q("es_806", 8, "medium", "Which is a point source of water pollution?", ["A pipe discharging from a factory", "Fertilizer runoff from many farms",
  "Oil washing off city streets", "Acid rain over a region"], "A",
  "Point sources come from one identifiable spot.", {"B": "That's nonpoint: many diffuse sources.",
  "C": "That's nonpoint runoff.", "D": "That's spread over a region."})
Q("es_807", 8, "medium", "What does a sanitary landfill's liner do?", ["Keeps leachate from reaching groundwater", "Speeds decomposition",
  "Burns trash", "Recycles metals"], "A",
  "Clay and plastic liners trap contaminated liquid.", {"B": "Landfills actually slow decomposition.",
  "C": "That's an incinerator.", "D": "That's a recycling plant."})
Q("es_808", 8, "hard", "Why does warm water discharged from a power plant harm fish?", ["Warm water holds less dissolved oxygen", "It adds nutrients",
  "It makes the water acidic", "It adds heavy metals"], "A",
  "Thermal pollution lowers oxygen while raising fish oxygen needs.",
  {"B": "Heat alone adds no nutrients.", "C": "Heat doesn't make water acidic.", "D": "Heat adds no metals."})

Q("es_906", 9, "medium", "Which agreement phased out CFCs?", ["The Montreal Protocol", "The Kyoto Protocol", "The Paris Agreement", "The Clean Air Act"], "A",
  "Signed in 1987, it's helping the ozone layer recover.",
  {"B": "Kyoto targeted greenhouse gases.", "C": "Paris targets climate change.", "D": "A US law, not the international CFC ban."})
Q("es_907", 9, "medium", "Which is a major human source of methane?", ["Livestock digestion", "Solar panels", "Wind farms", "Hydropower turbines"], "A",
  "Cattle release methane; rice paddies and landfills do too.",
  {"B": "Solar panels emit no methane.", "C": "Wind turbines emit no methane.", "D": "Turbines emit no methane."})
Q("es_908", 9, "hard", "What are the two main causes of rising sea levels?", ["Thermal expansion of water and melting land ice",
  "Melting sea ice and more rain", "Earthquakes and tides", "Ozone loss and acid rain"], "A",
  "Warmer water expands, and glaciers and ice sheets add water.",
  {"B": "Floating sea ice barely raises sea level.", "C": "These don't cause long-term rise.", "D": "Unrelated."})
