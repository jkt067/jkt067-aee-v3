"""AP Human Geography, questions 6–8 per unit. (US Gov unit 4 extras are in usgov_more.py.)"""
from _q import maker

SUBJECT = "ap_human_geography"
QUESTIONS = []
Q = maker(QUESTIONS)

Q("hg_106", 1, "medium", "What does a GIS (geographic information system) do?", ["Layers and analyzes different kinds of map data",
  "Measures earthquakes", "Prints paper maps only", "Counts the census by hand"], "A",
  "Layers like roads, income, and floodplains can be combined and analyzed.",
  {"B": "That's a seismograph.", "C": "GIS is digital and analytical.", "D": "GIS analyzes data; it doesn't collect it by hand."})
Q("hg_107", 1, "medium", "Studying a pattern at the national level, then within one city, changes the:", ["Scale of analysis", "Map projection",
  "Absolute location", "Site"], "A",
  "Patterns can look different at global, national, and local scales.",
  {"B": "Projection is how a globe is flattened.", "C": "That's a fixed position.", "D": "That's a place's physical features."})
Q("hg_108", 1, "hard", "The idea that people can adapt the environment in many ways, rather than being controlled by it, is:", ["Possibilism",
  "Environmental determinism", "Distance decay", "Diffusion"], "A",
  "The environment sets limits, but cultures choose how to respond.",
  {"B": "That says the environment controls human behavior.", "C": "That's about interaction falling with distance.",
   "D": "That's about spread of ideas."})

Q("hg_206", 2, "medium", "What does the dependency ratio compare?", ["People too young or old to work with working-age people",
  "Births with deaths", "Immigrants with emigrants", "Urban with rural people"], "A",
  "A high ratio means each worker supports more dependents.",
  {"B": "That's natural increase.", "C": "That's net migration.", "D": "That's urbanization."})
Q("hg_207", 2, "medium", "What did Thomas Malthus predict?", ["Population would grow faster than the food supply",
  "Food would always outpace population", "Population would stop growing in 1900", "Cities would empty out"], "A",
  "He expected famine and disease to check population growth.",
  {"B": "That's the opposite of his view.", "C": "He made no such prediction.", "D": "Unrelated to his work."})
Q("hg_208", 2, "hard", "People forced from their homes by conflict who stay inside their own country are:", ["Internally displaced persons",
  "Refugees", "Guest workers", "Asylum seekers abroad"], "A",
  "Refugees cross an international border; IDPs don't.",
  {"B": "Refugees cross a national border.", "C": "Guest workers move voluntarily for jobs.", "D": "They've left their country."})

Q("hg_306", 3, "medium", "Which language family includes English, Spanish, and Hindi?", ["Indo-European", "Sino-Tibetan", "Afro-Asiatic", "Austronesian"], "A",
  "They share a common ancestor language.",
  {"B": "That includes Mandarin.", "C": "That includes Arabic and Hebrew.", "D": "That includes Malay and Tagalog."})
Q("hg_307", 3, "medium", "Mecca, Jerusalem, and the Ganges River are examples of:", ["Sacred spaces", "Primate cities", "Formal regions only", "Ethnic enclaves"], "A",
  "Places with religious meaning to believers.",
  {"B": "Primate cities are about size.", "C": "Not the main idea here.", "D": "Those are ethnic neighborhoods."})
Q("hg_308", 3, "hard", "Judging another culture by your own culture's standards is:", ["Ethnocentrism", "Cultural relativism", "Acculturation", "Syncretism"], "A",
  "Cultural relativism is the opposite: understanding a culture on its own terms.",
  {"B": "That avoids judging by your own standards.", "C": "That's adopting traits of another culture.",
   "D": "That's blending cultures."})

Q("hg_406", 4, "medium", "Which is a centripetal force that unites a country?", ["A shared national holiday", "A separatist movement",
  "Ethnic conflict", "Language divisions"], "A",
  "Shared symbols and events build unity.",
  {"B": "That divides a state (centrifugal).", "C": "That divides a state.", "D": "That can divide a state."})
Q("hg_407", 4, "medium", "In a federal state like the US, power is:", ["Shared between national and regional governments",
  "Held only by the national government", "Held only by local governments", "Held by an outside power"], "A",
  "States have their own powers alongside the national government.",
  {"B": "That's a unitary state.", "C": "That's not a standard model.", "D": "That's a colony."})
Q("hg_408", 4, "hard", "Under the UN Law of the Sea, how far does a country's exclusive economic zone reach?", ["200 nautical miles from shore",
  "12 nautical miles", "3 nautical miles", "The middle of the ocean"], "A",
  "Countries control fishing and resources within 200 nautical miles.",
  {"B": "12 miles is the territorial sea.", "C": "That was an older limit.", "D": "Open seas beyond EEZs are international."})

Q("hg_506", 5, "medium", "The Second Agricultural Revolution was linked to:", ["The Industrial Revolution's new machines and methods",
  "The first domestication of plants", "Genetically modified crops", "The Columbian Exchange alone"], "A",
  "Better plows, crop rotation, and machines raised output in the 1700s–1800s.",
  {"B": "That's the First Agricultural Revolution.", "C": "That's the Third (Green Revolution era and later).",
   "D": "That spread crops but wasn't this revolution."})
Q("hg_507", 5, "medium", "What is a concern about genetically modified (GM) crops?", ["Loss of crop diversity and dependence on seed companies",
  "They always lower yields", "They can't be grown anywhere", "They use no technology"], "A",
  "Critics worry about corporate control and ecological effects.",
  {"B": "Many raise yields.", "C": "They're widely grown.", "D": "They're high-tech."})
Q("hg_508", 5, "hard", "Bid-rent theory says land closest to the city center:", ["Costs the most and goes to the highest bidders", "Is cheapest",
  "Is used for farming", "Has no value"], "A",
  "Accessibility makes central land expensive, so it goes to commerce.",
  {"B": "Land gets cheaper farther out.", "C": "Farming is pushed outward.", "D": "Central land is the most valuable."})

Q("hg_606", 6, "medium", "In central place theory, what is a good's range?", ["The farthest distance people will travel to buy it",
  "The minimum customers needed", "Its price", "How long it lasts"], "A",
  "Threshold is the minimum customers; range is the distance.",
  {"B": "That's the threshold.", "C": "Price isn't the range.", "D": "Unrelated."})
Q("hg_607", 6, "medium", "In many cities in developing countries, where are informal squatter settlements often found?", ["On the city's outskirts",
  "Only in the central business district", "Inside government buildings", "Only in wealthy suburbs"], "A",
  "Rapid migration outpaces housing, so settlements grow at the edges.",
  {"B": "The CBD is usually formal development.", "C": "Not a real pattern.", "D": "Wealthy areas are formal housing."})
Q("hg_608", 6, "hard", "What does New Urbanism promote?", ["Walkable neighborhoods with mixed uses", "Car-only suburbs",
  "Tall towers far apart", "Separate zones for every use"], "A",
  "Homes, shops, and jobs near each other reduce driving.",
  {"B": "That's what it opposes.", "C": "It favors human-scale streets.", "D": "It favors mixing uses."})

Q("hg_706", 7, "medium", "In Weber's least-cost theory, a bottling plant (bulk-gaining) locates:", ["Near the market", "Near the raw materials",
  "Far from both", "Anywhere; location doesn't matter"], "A",
  "The product gets heavier, so ship it a short distance.",
  {"B": "That's for bulk-reducing industries like copper.", "C": "That raises costs.", "D": "Transport costs matter."})
Q("hg_707", 7, "medium", "Factories close in older industrial regions of rich countries as production moves abroad. What is this?", ["Deindustrialization",
  "Industrialization", "Agglomeration", "Gentrification"], "A",
  "Jobs shift toward services at home and manufacturing abroad.",
  {"B": "That's factories growing.", "C": "That's firms clustering.", "D": "That's neighborhood change."})
Q("hg_708", 7, "hard", "Small loans to people, often women, to start businesses in developing countries are called:", ["Microloans (microcredit)",
  "Foreign aid grants", "Tariffs", "Sovereign debt"], "A",
  "Microcredit can raise incomes and women's economic power.",
  {"B": "Grants don't need repaying.", "C": "Tariffs are taxes on imports.", "D": "That's a government's borrowing."})
