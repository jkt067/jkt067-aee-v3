"""AP US History, questions 6–8 per period. (World History and Gov extras are in world_more.py.)"""
from _q import maker

SUBJECT = "ap_us_history"
QUESTIONS = []
Q = maker(QUESTIONS)

Q("us_106", 1, "medium", "Which goals are often summed up as 'God, gold, and glory' for Spanish explorers?", ["Spreading Christianity, gaining wealth, and winning fame",
  "Finding farmland for families", "Escaping religious persecution", "Ending slavery"], "A",
  "Religious mission, riches, and prestige drove Spanish expansion.",
  {"B": "That fits later English settlers more than conquistadors.", "C": "That fits the Pilgrims and Puritans.",
   "D": "The Spanish relied on forced labor."})
Q("us_107", 1, "medium", "How did many Native peoples of the Northeast live before contact?", ["Mixing farming with hunting and gathering in semi-permanent villages",
  "Herding cattle", "Living in large stone cities", "Only fishing on the open ocean"], "A",
  "Groups like the Iroquois farmed maize, beans, and squash and also hunted.",
  {"B": "Cattle came with Europeans.", "C": "Large stone cities were in Mesoamerica.", "D": "They used many resources."})
Q("us_108", 1, "hard", "What did the Treaty of Tordesillas (1494) do?", ["Divided newly claimed lands between Spain and Portugal",
  "Ended war between England and France", "Gave North America to England", "Banned the slave trade"], "A",
  "A line through the Atlantic gave most of the Americas to Spain and Brazil to Portugal.",
  {"B": "Different conflict and treaties.", "C": "England wasn't part of it.", "D": "It didn't touch the slave trade."})

Q("us_206", 2, "medium", "Why is the Mayflower Compact (1620) significant?", ["It was an early agreement for self-government by the colonists",
  "It ended the Pequot War", "It created the Church of England", "It set up tobacco farming"], "A",
  "The Pilgrims agreed to make and follow their own laws.",
  {"B": "That came later (1638).", "C": "That came from Henry VIII.", "D": "That was Virginia."})
Q("us_207", 2, "medium", "What best describes New England's colonial economy?", ["Small farms, fishing, shipbuilding, and trade",
  "Large tobacco plantations", "Sugar plantations", "Silver mining"], "A",
  "Rocky soil and a cold climate favored mixed economies and the sea.",
  {"B": "That's the Chesapeake.", "C": "That's the Caribbean.", "D": "That's Spanish America."})
Q("us_208", 2, "hard", "What was a result of the Stono Rebellion (1739)?", ["South Carolina passed harsher slave codes",
  "Slavery ended in South Carolina", "Britain banned slavery", "Enslaved people gained the vote"], "A",
  "Colonists tightened control after the largest uprising in the colonies.",
  {"B": "Slavery grew.", "C": "Britain didn't end slavery until 1833.", "D": "That never happened."})

Q("us_306", 3, "medium", "What did the Northwest Ordinance (1787) do?", ["Set how territories became states and banned slavery there",
  "Created a national bank", "Started the Constitutional Convention", "Bought Louisiana"], "A",
  "It was one of the Articles of Confederation's major successes.",
  {"B": "That was Hamilton's plan (1791).", "C": "Unrelated.", "D": "That was 1803."})
Q("us_307", 3, "medium", "What did Alexander Hamilton's financial plan include?", ["A national bank and federal assumption of state debts",
  "Ending all tariffs", "Giving states control of money", "Abolishing the national debt immediately"], "A",
  "He aimed to build national credit and tie wealthy elites to the government.",
  {"B": "He supported tariffs.", "C": "He wanted national control.", "D": "He used the debt to build credit."})
Q("us_308", 3, "hard", "What did Washington warn against in his Farewell Address (1796)?", ["Permanent foreign alliances and political parties",
  "A strong navy", "Westward expansion", "Trade with Europe"], "A",
  "He feared parties and entangling alliances would divide the nation.",
  {"B": "Not his main warning.", "C": "Not his warning.", "D": "He supported trade."})

Q("us_406", 4, "medium", "Which case established judicial review?", ["Marbury v. Madison (1803)", "Gibbons v. Ogden (1824)", "Worcester v. Georgia (1832)",
  "McCulloch v. Maryland (1819)"], "A",
  "The Court claimed the power to strike down unconstitutional laws.",
  {"B": "That gave Congress control of interstate commerce.", "C": "That upheld Cherokee sovereignty.",
   "D": "That upheld the national bank."})
Q("us_407", 4, "medium", "What did the Erie Canal (1825) do?", ["Linked the Great Lakes to New York City, cutting shipping costs",
  "Connected the Atlantic and Pacific", "Linked the South to Mexico", "Moved cotton to Britain"], "A",
  "It made New York a commercial center and helped settle the Midwest.",
  {"B": "That's the Panama Canal (1914).", "C": "Unrelated.", "D": "Ships did that."})
Q("us_408", 4, "hard", "What did the Seneca Falls Convention (1848) call for?", ["Women's rights, including the right to vote",
  "Ending the Mexican War", "Temperance only", "Native American removal"], "A",
  "Its Declaration of Sentiments echoed the Declaration of Independence.",
  {"B": "Unrelated.", "C": "Temperance was a separate movement.", "D": "Unrelated."})

Q("us_506", 5, "medium", "What was Manifest Destiny?", ["The belief that the US was meant to expand across the continent",
  "A policy to stay out of foreign wars", "A plan to free enslaved people", "A treaty with Britain"], "A",
  "It justified expansion into Texas, Oregon, and the Southwest.",
  {"B": "That's isolationism.", "C": "Unrelated.", "D": "It was an idea, not a treaty."})
Q("us_507", 5, "medium", "Which part of the Compromise of 1850 angered Northerners most?", ["A stricter Fugitive Slave Act",
  "California entering as a free state", "Ending the slave trade in Washington, D.C.", "Settling the Texas border"], "A",
  "It forced Northerners to help return people who escaped slavery.",
  {"B": "That pleased the North.", "C": "That pleased the North.", "D": "That was a minor issue."})
Q("us_508", 5, "hard", "What were Black Codes (1865–66)?", ["Southern laws restricting the freedom of formerly enslaved people",
  "Federal laws protecting voting", "Union army rules", "Laws ending segregation"], "A",
  "They limited work, movement, and rights, prompting stronger federal action.",
  {"B": "They were state laws that did the opposite.", "C": "Unrelated.", "D": "They created restrictions."})

Q("us_606", 6, "medium", "What were political machines like Tammany Hall?", ["City organizations that traded favors and jobs for votes",
  "Factories making voting machines", "Labor unions", "Reform groups fighting corruption"], "A",
  "Bosses like William Tweed ran cities through patronage.",
  {"B": "Not literal machines.", "C": "Unions organized workers.", "D": "They were the target of reformers."})
Q("us_607", 6, "medium", "What did the Interstate Commerce Act (1887) do?", ["Began federal regulation of railroads", "Broke up monopolies",
  "Created the Federal Reserve", "Set an 8-hour workday"], "A",
  "It set up the first federal regulatory agency.",
  {"B": "That was the Sherman Antitrust Act's aim.", "C": "That was 1913.", "D": "That came later."})
Q("us_608", 6, "hard", "What did the Sherman Antitrust Act (1890) ban?", ["Combinations that restrain trade, like monopolies", "Labor unions only",
  "Immigration from Asia", "Railroad construction"], "A",
  "It was weakly enforced at first and even used against unions.",
  {"B": "It was aimed at business, though courts used it against unions.", "C": "That's the Chinese Exclusion Act.", "D": "Unrelated."})

Q("us_706", 7, "medium", "What did the US gain after the Spanish-American War (1898)?", ["The Philippines, Puerto Rico, and Guam", "Canada",
  "Alaska", "Hawaii through the war treaty"], "A",
  "The war made the US an overseas empire.", {"B": "Never part of the US.", "C": "Bought from Russia in 1867.",
  "D": "Hawaii was annexed separately in 1898."})
Q("us_707", 7, "medium", "What was the Great Migration?", ["The movement of millions of Black Americans from the South to Northern cities",
  "Immigration from Europe in the 1840s", "Settlers moving to Oregon", "The Dust Bowl migration to California"], "A",
  "People left Jim Crow and sought industrial jobs, starting around WWI.",
  {"B": "That's Irish and German immigration.", "C": "That's the Oregon Trail.", "D": "That's the 1930s 'Okies'."})
Q("us_708", 7, "hard", "What caused the Dust Bowl of the 1930s?", ["Drought plus farming methods that stripped grassland soil",
  "Floods on the Mississippi", "A volcanic eruption", "The stock market crash"], "A",
  "Plowed-up prairie blew away in dry years.",
  {"B": "Drought, not floods.", "C": "Unrelated.", "D": "The crash didn't cause the dust storms."})

Q("us_806", 8, "medium", "What was the Cuban Missile Crisis (1962)?", ["A standoff over Soviet nuclear missiles in Cuba", "The failed Bay of Pigs invasion",
  "A war between the US and Cuba", "A trade dispute"], "A",
  "Kennedy's naval quarantine led the USSR to remove the missiles.",
  {"B": "That was 1961, a separate event.", "C": "No war broke out.", "D": "It was about nuclear weapons."})
Q("us_807", 8, "medium", "Which programs were part of Lyndon Johnson's Great Society?", ["Medicare and Medicaid", "Social Security",
  "The Marshall Plan", "The GI Bill"], "A",
  "Created in 1965 to expand health care for older and low-income Americans.",
  {"B": "That was the New Deal (1935).", "C": "That was postwar aid to Europe.", "D": "That was 1944."})
Q("us_808", 8, "hard", "What did the Watergate scandal lead to?", ["Nixon's resignation in 1974", "Nixon's reelection in 1976",
  "The end of the Vietnam draft", "The impeachment and removal of Nixon by the Senate"], "A",
  "Facing likely impeachment, Nixon resigned.",
  {"B": "Nixon was reelected in 1972; he resigned before 1976.", "C": "The draft ended separately in 1973.",
   "D": "He resigned before an impeachment vote."})

Q("us_906", 9, "medium", "Which 1987 agreement between Reagan and Gorbachev eliminated a class of nuclear missiles?", ["The INF Treaty", "SALT I",
  "The Nuclear Test Ban Treaty", "NATO"], "A",
  "It removed intermediate-range nuclear missiles.",
  {"B": "SALT I was 1972 under Nixon.", "C": "That was 1963.", "D": "NATO is an alliance."})
Q("us_907", 9, "medium", "What happened to the federal budget in the late 1990s?", ["It ran a surplus", "It had record deficits",
  "It was abolished", "It doubled every year"], "A",
  "A strong economy and budget deals produced surpluses from 1998 to 2001.",
  {"B": "Big deficits came before and after.", "C": "There is always a budget.", "D": "Unrelated."})
Q("us_908", 9, "hard", "What triggered the 2008 financial crisis?", ["The collapse of the housing market and risky mortgage lending",
  "A war in Europe", "The end of the gold standard", "A rise in tariffs"], "A",
  "Defaults on subprime mortgages spread losses through banks.",
  {"B": "Unrelated.", "C": "That was 1971.", "D": "Unrelated."})
