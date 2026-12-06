"""AP Human Geography."""
from _q import maker

SUBJECT = "ap_human_geography"
UNITS = {1: "Thinking Geographically", 2: "Population and Migration Patterns and Processes", 3: "Cultural Patterns and Processes",
         4: "Political Patterns and Processes", 5: "Agriculture and Rural Land-Use Patterns and Processes",
         6: "Cities and Urban Land-Use Patterns and Processes", 7: "Industrial and Economic Development Patterns and Processes"}
QUESTIONS = []
Q = maker(QUESTIONS)

Q("hg_101", 1, "easy", "Which map projection keeps shapes accurate near the equator but greatly enlarges areas near the poles?", ["Mercator", "Robinson",
  "Peters (Gall-Peters)", "Goode homolosine"], "A",
  "Mercator preserves direction and local shape, so Greenland looks as big as Africa.",
  {"B": "Robinson compromises, distorting everything a little.", "C": "Peters keeps area accurate and distorts shape.",
   "D": "Goode interrupts the oceans to keep land area accurate."})
Q("hg_102", 1, "medium", "What is the difference between site and situation?", ["Site is a place's physical features; situation is its location relative to other places",
  "Site is relative location; situation is absolute location", "They mean the same thing", "Site is population; situation is climate"], "A",
  "A city's site might be a harbor; its situation might be on a major trade route.",
  {"B": "That's reversed and mixes up the terms.", "C": "They describe different things.", "D": "Neither is about population or climate."})
Q("hg_103", 1, "medium", "A region defined by a central point and the activity around it, like a TV station's viewing area, is a:", ["Functional (nodal) region",
  "Formal region", "Perceptual region", "Political boundary"], "A",
  "Functional regions are organized around a node.", {"B": "Formal regions share a common trait, like a language.",
  "C": "Perceptual regions exist in people's minds, like 'the South'.", "D": "A boundary isn't a type of region."})
Q("hg_104", 1, "medium", "As distance from a place increases, interaction with it decreases. What is this?", ["Distance decay", "Time-space compression",
  "Relocation diffusion", "Spatial association"], "A",
  "Farther places have less contact with each other.", {"B": "That's technology making places feel closer.",
  "C": "That's people carrying ideas as they move.", "D": "That's two patterns appearing together."})
Q("hg_105", 1, "hard", "A map shows population density by shading each county. What kind of map is this?", ["Choropleth", "Dot density", "Isoline", "Cartogram"], "A",
  "Choropleth maps shade areas by data value.", {"B": "Dot maps place a dot for each unit counted.",
  "C": "Isoline maps connect equal values with lines.", "D": "Cartograms resize areas by data value."})

Q("hg_201", 2, "easy", "Population density measured as people per unit of farmable land is:", ["Physiological density", "Arithmetic density",
  "Agricultural density", "Carrying capacity"], "A",
  "It shows the pressure on land that can grow food.", {"B": "Arithmetic density uses total land area.",
  "C": "Agricultural density is farmers per unit of farmland.", "D": "That's the population an area can support."})
Q("hg_202", 2, "medium", "A country has a crude birth rate of 30 and a crude death rate of 10 per 1,000. What is its rate of natural increase?", ["2%", "20%",
  "3%", "4%"], "A",
  "(30 − 10)/1,000 = 20 per 1,000 = 2%.", {"B": "20 per 1,000 is 2 per 100, so 2%.", "C": "That's the birth rate alone.",
  "D": "Subtract the death rate, don't add it."},
  check="100*(30-10)/1000")
Q("hg_203", 2, "medium", "In which stage of the demographic transition model is population growth fastest?", ["Stage 2", "Stage 1", "Stage 4", "Stage 5"], "A",
  "Death rates fall while birth rates stay high.", {"B": "Both rates are high, so growth is slow.",
  "C": "Both rates are low.", "D": "Births may fall below deaths."})
Q("hg_204", 2, "medium", "War forces people to leave their homes. What kind of factor is this?", ["A push factor", "A pull factor", "An intervening opportunity", "Chain migration"], "A",
  "Push factors drive people away from where they live.", {"B": "Pull factors attract people to a new place.",
  "C": "That's an opportunity found along the way.", "D": "That's following family who moved earlier."})
Q("hg_205", 2, "hard", "Ravenstein's laws of migration say most migrants:", ["Move short distances", "Move across continents",
  "Are elderly", "Never return home"], "A",
  "Most moves are local; long moves usually end in big cities.", {"B": "Most moves are short.",
  "C": "Young adults move most.", "D": "Each migration flow produces a counterflow."})

Q("hg_301", 3, "easy", "A religion that actively seeks new members worldwide is a:", ["Universalizing religion", "Ethnic religion", "Animistic religion", "Folk custom"], "A",
  "Christianity, Islam, and Buddhism are universalizing.", {"B": "Ethnic religions, like Hinduism, are tied to a people and place.",
  "C": "Animism sees spirits in nature and rarely seeks converts.", "D": "Folk customs aren't a type of religion."})
Q("hg_302", 3, "medium", "An idea spreads from big cities to smaller towns, skipping rural areas. What kind of diffusion is this?", ["Hierarchical",
  "Contagious", "Stimulus", "Relocation"], "A",
  "It spreads down a hierarchy of places.", {"B": "Contagious spreads evenly to nearby places.",
  "C": "Stimulus changes the idea as it spreads.", "D": "Relocation spreads by people moving."})
Q("hg_303", 3, "medium", "McDonald's sells a McAloo Tikki burger in India. What does this show?", ["Stimulus diffusion", "Hierarchical diffusion",
  "Cultural assimilation", "Contagious diffusion"], "A",
  "The idea spread but changed to fit local culture.", {"B": "That's about the path, not the change.",
  "C": "Assimilation is a group adopting the dominant culture.", "D": "That's spreading to neighbors unchanged."})
Q("hg_304", 3, "medium", "A language used for communication between people with different native languages is a:", ["Lingua franca", "Dialect", "Isolate", "Pidgin's parent"], "A",
  "English and Swahili serve as lingua francas.", {"B": "A dialect is a regional form of one language.",
  "C": "An isolate has no known relatives.", "D": "That's not a term in this sense."})
Q("hg_305", 3, "hard", "Immigrants adopt the host culture's language and customs, losing their own. What is this?", ["Assimilation", "Acculturation",
  "Syncretism", "Multiculturalism"], "A",
  "Assimilation means the original culture is largely replaced.", {"B": "Acculturation adopts some traits while keeping one's own.",
  "C": "Syncretism blends cultures into something new.", "D": "Multiculturalism keeps several cultures side by side."})

Q("hg_401", 4, "easy", "A nation-state is:", ["A state whose people mostly share one national identity", "A state with many nations",
  "A nation with no state", "A colony"], "A",
  "Japan and Iceland are close examples.", {"B": "That's a multinational state.", "C": "That's a stateless nation, like the Kurds.",
  "D": "Colonies are controlled by other states."})
Q("hg_402", 4, "medium", "Drawing district lines to concentrate the other party's voters into a few districts is called:", ["Packing", "Cracking",
  "Reapportionment", "Devolution"], "A",
  "Packing wastes the other side's votes in lopsided districts.", {"B": "Cracking spreads them thinly across many districts.",
  "C": "Reapportionment shifts seats among states after a census.", "D": "Devolution moves power to regions."})
Q("hg_403", 4, "medium", "Scotland gaining its own parliament within the UK is an example of:", ["Devolution", "Irredentism", "Balkanization", "Annexation"], "A",
  "Power moved from the central government to a region.", {"B": "Irredentism is claiming land with your ethnic group.",
  "C": "Balkanization is breaking into small hostile states.", "D": "Annexation is taking territory."})
Q("hg_404", 4, "medium", "A boundary drawn along a river or mountain range is a:", ["Physical (natural) boundary", "Geometric boundary",
  "Antecedent boundary", "Superimposed boundary"], "A",
  "It follows a natural feature.", {"B": "Geometric boundaries follow straight lines.",
  "C": "Antecedent boundaries were drawn before settlement.", "D": "Superimposed boundaries were forced by outside powers."})
Q("hg_405", 4, "hard", "The European Union is an example of:", ["Supranationalism", "Devolution", "Ethnic cleansing", "Colonialism"], "A",
  "States give up some power to a larger organization.", {"B": "That moves power downward, not upward.",
  "C": "That's forced removal of a group.", "D": "That's control of distant territory."})

Q("hg_501", 5, "easy", "Where did the first agricultural revolution begin?", ["The Fertile Crescent, among other hearths", "Western Europe",
  "North America", "Australia"], "A",
  "Farming arose independently in several hearths; the Fertile Crescent is the best known.",
  {"B": "Farming reached Europe from Southwest Asia.", "C": "North America had its own crops, but later.", "D": "Australia wasn't an early hearth."})
Q("hg_502", 5, "medium", "The Green Revolution of the mid-1900s mainly involved:", ["High-yield seeds, fertilizer, and irrigation", "Organic farming",
  "Plowing with animals", "Ending all pesticide use"], "A",
  "It greatly raised yields, especially in Asia and Latin America.", {"B": "It relied on chemical inputs.",
  "C": "That's much older farming.", "D": "Pesticide use grew."})
Q("hg_503", 5, "medium", "In von Thünen's model, which activity locates closest to the market?", ["Market gardening and dairy", "Grain farming",
  "Ranching", "Forestry for firewood only far away"], "A",
  "Perishable, heavy-to-ship goods need to be near the city.", {"B": "Grain ships well, so it's farther out.",
  "C": "Ranching needs lots of cheap land, farthest out.", "D": "In the model, wood was in the second ring, close by, because it was heavy."})
Q("hg_504", 5, "medium", "Moving herds seasonally between highland and lowland pastures is:", ["Transhumance", "Shifting cultivation", "Intensive farming", "Monocropping"], "A",
  "Herders follow the seasons for grass.", {"B": "That clears and abandons fields.",
  "C": "That uses lots of labor on little land.", "D": "That grows one crop."})
Q("hg_505", 5, "hard", "Which is a feature of commercial agriculture?", ["Farmers grow crops mainly to sell", "Most food is eaten by the farm family",
  "Very little machinery", "A large share of the workforce farms"], "A",
  "Typical of developed countries.", {"B": "That's subsistence farming.", "C": "Commercial farms use lots of machinery.",
  "D": "In commercial systems, few people farm."})

Q("hg_601", 6, "easy", "A city much larger than the next-largest city in its country is a:", ["Primate city", "Megacity", "Edge city", "Boomburb"], "A",
  "Paris is a classic example.", {"B": "A megacity has over 10 million people.", "C": "An edge city is a suburban business hub.",
  "D": "A boomburb is a fast-growing suburb."})
Q("hg_602", 6, "medium", "In the rank-size rule, a country's 2nd-largest city has 1/2 the largest city's population. If the largest has 6 million, how many does the 3rd have?",
  ["2 million", "3 million", "1.5 million", "4 million"], "A",
  "The nth city is 1/n of the largest: 6/3 = 2 million.", {"B": "That's the 2nd city.", "C": "That's the 4th city.",
  "D": "That's 6 − 2. Divide by the rank instead."},
  check="6/3")
Q("hg_603", 6, "medium", "Which model shows a city as rings around the central business district?", ["Concentric zone (Burgess)", "Sector (Hoyt)",
  "Multiple nuclei", "Galactic city"], "A",
  "Burgess described rings based on Chicago.", {"B": "Hoyt used wedges along transport lines.",
  "C": "That has several centers.", "D": "That describes sprawling suburbs around a beltway."})
Q("hg_604", 6, "medium", "Wealthier people move into a poor neighborhood, raising costs and displacing residents. What is this?", ["Gentrification",
  "Redlining", "Urban sprawl", "Blockbusting"], "A",
  "Renovation raises rents and pushes out longtime residents.", {"B": "Redlining denied loans in certain areas.",
  "C": "Sprawl is spread-out development.", "D": "Blockbusting played on racial fears to buy homes cheaply."})
Q("hg_605", 6, "hard", "What is a goal of 'smart growth' policies?", ["Compact, walkable development that limits sprawl", "More highways to suburbs",
  "Low-density housing only", "Ending public transit"], "A",
  "Mixed-use, dense development near transit.", {"B": "That encourages sprawl.", "C": "That spreads development out.",
  "D": "Smart growth supports transit."})

Q("hg_701", 7, "easy", "Which sector of the economy includes manufacturing?", ["Secondary", "Primary", "Tertiary", "Quaternary"], "A",
  "Secondary turns raw materials into products.", {"B": "Primary extracts resources, like farming and mining.",
  "C": "Tertiary provides services.", "D": "Quaternary handles information and research."})
Q("hg_702", 7, "medium", "In Rostow's model, which stage comes right after 'preconditions for takeoff'?", ["Takeoff", "Traditional society",
  "Drive to maturity", "High mass consumption"], "A",
  "The order: traditional, preconditions, takeoff, drive to maturity, high mass consumption.",
  {"B": "That's the first stage.", "C": "That follows takeoff.", "D": "That's the last stage."})
Q("hg_703", 7, "medium", "In Wallerstein's world-systems theory, which countries supply raw materials and cheap labor?", ["Periphery", "Core",
  "Semi-periphery", "Supranational"], "A",
  "The periphery is exploited by the core.", {"B": "Core countries are wealthy and industrialized.",
  "C": "The semi-periphery is in between.", "D": "That's not a category in the theory."})
Q("hg_704", 7, "medium", "Factories near the US–Mexico border that assemble imported parts for export are:", ["Maquiladoras", "Special economic zones in China",
  "Export processing zones in Ireland only", "Cottage industries"], "A",
  "They grew after NAFTA, using cheaper labor.", {"B": "Those are China's version, not on the US border.",
  "C": "That's a general term; maquiladoras are the Mexican case.", "D": "Cottage industry is small home-based work."})
Q("hg_705", 7, "hard", "Which measure combines life expectancy, education, and income?", ["Human Development Index (HDI)", "Gross Domestic Product (GDP)",
  "Gender Inequality Index", "Gini coefficient"], "A",
  "The UN's HDI goes beyond income alone.", {"B": "GDP measures output only.", "C": "That measures gender gaps.",
  "D": "That measures income inequality."})
