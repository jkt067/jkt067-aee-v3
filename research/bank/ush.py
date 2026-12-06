"""AP US History (nine periods). Wrong choices are real people, events, or policies from nearby periods."""
from _q import maker

SUBJECT = "ap_us_history"
UNITS = {1: "Period 1: 1491–1607", 2: "Period 2: 1607–1754", 3: "Period 3: 1754–1800", 4: "Period 4: 1800–1848",
         5: "Period 5: 1844–1877", 6: "Period 6: 1865–1898", 7: "Period 7: 1890–1945", 8: "Period 8: 1945–1980",
         9: "Period 9: 1980–Present"}
QUESTIONS = []
Q = maker(QUESTIONS)

# Period 1
Q("us_101", 1, "easy", "What was the Columbian Exchange?", ["The transfer of plants, animals, people, and diseases between the Americas and Afro-Eurasia",
  "The 1494 treaty dividing new lands between Spain and Portugal", "Spain's system of forced Native labor", "The trade of furs between the French and Native nations"], "A",
  "After 1492, crops like maize and potatoes went east; horses, cattle, wheat, and smallpox came west.",
  {"B": "That's the Treaty of Tordesillas.", "C": "That's the encomienda system.", "D": "That's the French fur trade, a later and narrower exchange."})
Q("us_102", 1, "medium", "What was the encomienda system?", ["Spanish colonists were granted Native labor in return for 'protection' and Christian teaching",
  "The mixing of plants and animals between hemispheres", "A ranking of people in Spanish colonies by ancestry", "English land grants given to settlers who paid passage"], "A",
  "In practice it became forced labor, especially in mines and on farms.",
  {"B": "That's the Columbian Exchange.", "C": "That's the casta system.", "D": "That's the headright system in English Virginia."})
Q("us_103", 1, "medium", "What caused the most Native American deaths after European contact?", ["Epidemic diseases like smallpox", "Wars with Spanish conquistadors",
  "Famine from the loss of farmland", "Forced labor in silver mines"], "A",
  "Natives had no immunity to Old World diseases, which killed most of many populations.",
  {"B": "Wars were deadly, but disease killed far more people.", "C": "Famine followed in places, but disease was the main killer.",
   "D": "Mine labor was brutal, but epidemics killed far more."})
Q("us_104", 1, "medium", "How did the Pueblo peoples of the Southwest mainly live before contact?", ["Farming maize with irrigation in permanent towns",
  "Hunting buffalo on horseback across the Plains", "Fishing and gathering in the rich Pacific Northwest", "Moving seasonally between hunting grounds in the Northeast"], "A",
  "The dry Southwest pushed them to irrigate maize and build multistory adobe towns.",
  {"B": "Plains horse culture came after Europeans brought horses.", "C": "That describes Northwest peoples like the Chinook.",
   "D": "That's closer to some Northeastern woodland peoples."})
Q("us_105", 1, "hard", "Who argued in the Valladolid debate (1550) that Native Americans were fully human and shouldn't be enslaved?", ["Bartolomé de las Casas",
  "Juan Ginés de Sepúlveda", "Hernán Cortés", "Juan de Oñate"], "A",
  "Las Casas, a Dominican friar, condemned Spanish abuse of Native peoples.",
  {"B": "Sepúlveda argued the opposite: that Natives could be conquered.", "C": "Cortés conquered the Aztecs; he didn't defend Native rights.",
   "D": "Oñate led a brutal conquest of New Mexico."})

# Period 2
Q("us_201", 2, "easy", "What was the main cash crop of the Chesapeake colonies?", ["Tobacco", "Cotton", "Sugar", "Rice"], "A",
  "Tobacco drove Virginia and Maryland's economies and their demand for labor.",
  {"B": "Cotton boomed only after the cotton gin (1793).", "C": "Sugar dominated the Caribbean colonies.",
   "D": "Rice was the main crop of South Carolina, not the Chesapeake."})
Q("us_202", 2, "medium", "What did Bacon's Rebellion (1676) lead Virginia planters to do?", ["Rely more on enslaved Africans instead of indentured servants",
  "Grant land to all former indentured servants", "Sign lasting peace treaties with Native nations", "Give up tobacco for wheat"], "A",
  "Planters feared armed, landless former servants and turned to enslaved labor.",
  {"B": "Planters tried to limit poor whites' power, not reward them.", "C": "The rebels attacked Native peoples; peace didn't follow.",
   "D": "Tobacco stayed Virginia's main crop."})
Q("us_203", 2, "medium", "What was the First Great Awakening?", ["A religious revival stressing personal faith and emotion",
  "An intellectual movement stressing reason and natural rights", "Colonial protests against British taxes", "A wave of reform movements like temperance"], "A",
  "Preachers like Whitefield and Edwards challenged established churches in the 1730s–40s.",
  {"B": "That's the Enlightenment.", "C": "Tax protests came in the 1760s.", "D": "That's tied to the Second Great Awakening, in the 1800s."})
Q("us_204", 2, "medium", "What was salutary neglect?", ["Britain's loose enforcement of trade laws in the colonies", "Britain's strict enforcement of the Navigation Acts",
  "Britain's ban on settlement west of the Appalachians", "Colonial refusal to buy British goods"], "A",
  "Lax enforcement before 1763 let colonies grow used to running their own affairs.",
  {"B": "That's the opposite, and it's what ended salutary neglect after 1763.", "C": "That's the Proclamation of 1763.",
   "D": "That's a boycott, a later colonial protest."})
Q("us_205", 2, "hard", "Mercantilism held that colonies existed to:", ["Supply raw materials and buy goods from the mother country",
  "Trade freely with any nation that paid the best price", "Govern themselves without interference", "Produce gold to pay off European debts only"], "A",
  "The Navigation Acts tried to keep colonial trade inside the empire.",
  {"B": "That's free trade, which mercantilism opposed.", "C": "Self-government grew under salutary neglect, but wasn't mercantilism's goal.",
   "D": "Gold mattered, but colonies were also meant as suppliers and markets."})

# Period 3
Q("us_301", 3, "easy", "What did the Proclamation of 1763 do?", ["Banned colonial settlement west of the Appalachians", "Taxed printed paper in the colonies",
  "Closed Boston Harbor", "Let British soldiers be housed in colonists' homes"], "A",
  "After the French and Indian War, Britain wanted to avoid costly wars with Native nations.",
  {"B": "That's the Stamp Act (1765).", "C": "That's one of the Coercive Acts (1774).", "D": "That's the Quartering Act (1765)."})
Q("us_302", 3, "medium", "What was the colonists' main objection to the Stamp Act (1765)?", ["Taxation without representation in Parliament",
  "The tax was the highest in the empire", "It taxed only tea", "It was passed by their own assemblies"], "A",
  "Colonists argued only their own elected assemblies could tax them.",
  {"B": "The tax was light; the principle mattered more.", "C": "It taxed printed paper; the tea tax came later.",
   "D": "Parliament passed it, which was the problem."})
Q("us_303", 3, "medium", "What did Thomas Paine's Common Sense (1776) argue?", ["The colonies should declare independence from Britain",
  "The colonies should seek reconciliation with the king", "The colonies should accept Parliament's taxes", "The colonies should form a monarchy of their own"], "A",
  "It made a plain-language case against monarchy and for independence.",
  {"B": "That was the Olive Branch Petition's aim, which Paine rejected.", "C": "Paine opposed British rule entirely.",
   "D": "Paine attacked monarchy itself."})
Q("us_304", 3, "medium", "Why was Shays' Rebellion (1786–87) important?", ["It convinced many leaders the Articles of Confederation were too weak",
  "It began the Revolutionary War", "It led directly to the Bill of Rights", "It ended the Whiskey tax"], "A",
  "The national government couldn't respond, adding pressure for a new Constitution.",
  {"B": "The Revolution began at Lexington and Concord in 1775.", "C": "The Bill of Rights came from Anti-Federalist demands later.",
   "D": "That's the Whiskey Rebellion (1794), under the Constitution."})
Q("us_305", 3, "hard", "Which compromise at the Constitutional Convention created a two-house Congress?", ["The Great (Connecticut) Compromise",
  "The Three-Fifths Compromise", "The Missouri Compromise", "The Compromise of 1850"], "A",
  "Equal state representation in the Senate, population-based in the House.",
  {"B": "That counted enslaved people for representation and taxes.", "C": "That was 1820, about slavery in new states.",
   "D": "That was about slavery after the Mexican-American War."})

# Period 4
Q("us_401", 4, "easy", "What did the Louisiana Purchase (1803) do?", ["Roughly doubled the size of the United States", "Added Florida to the United States",
  "Ended the War of 1812", "Added the Southwest after war with Mexico"], "A",
  "Jefferson bought it from France for about $15 million.",
  {"B": "Spain gave up Florida in the Adams-Onís Treaty (1819).", "C": "The Treaty of Ghent (1814) ended that war.",
   "D": "That's the Mexican Cession (1848)."})
Q("us_402", 4, "medium", "What did the Monroe Doctrine (1823) declare?", ["European powers should not colonize the Americas further",
  "The US would join European alliances against Spain", "The US had a right to spread across the continent", "The US would police Latin America's debts"], "A",
  "It warned Europe against new colonies in the Western Hemisphere.",
  {"B": "It kept the US out of European affairs.", "C": "That's Manifest Destiny (1840s).",
   "D": "That's the Roosevelt Corollary (1904)."})
Q("us_403", 4, "medium", "What did the Indian Removal Act (1830) lead to?", ["Forced relocation of Southeastern nations, including the Trail of Tears",
  "US citizenship for all Native Americans", "Breaking reservations into individual plots", "A Supreme Court ruling that Georgia had no power over the Cherokee, which was enforced"], "A",
  "Jackson's policy forced the Cherokee and others west of the Mississippi.",
  {"B": "That came with the Indian Citizenship Act of 1924.", "C": "That's the Dawes Act (1887).",
   "D": "Worcester v. Georgia (1832) said that, but Jackson didn't enforce it."})
Q("us_404", 4, "medium", "How did the cotton gin (1793) affect slavery?", ["It made cotton very profitable and expanded slavery",
  "It reduced the need for enslaved labor", "It moved cotton farming to the North", "It led Congress to ban the slave trade"], "A",
  "Cleaning cotton faster made growing it far more profitable, so slavery spread west.",
  {"B": "Many expected that, but the cotton boom increased demand for enslaved labor.", "C": "Cotton grew in the South; Northern mills bought it.",
   "D": "The 1808 ban came from other pressures and didn't stop the domestic slave trade."})
Q("us_405", 4, "hard", "What was the Second Great Awakening linked to?", ["Reform movements like abolition and temperance", "The colonists' break with Britain",
  "The rise of the Federalist Party", "Restrictions on immigration"], "A",
  "Revival energy in the early 1800s fed efforts to perfect society.",
  {"B": "That's linked more to the First Great Awakening and Enlightenment.", "C": "The Federalists faded after 1815.",
   "D": "Nativist movements came from different causes."})

# Period 5
Q("us_501", 5, "easy", "What did the Emancipation Proclamation (1863) do?", ["Declared enslaved people in Confederate-held areas free",
  "Ended slavery everywhere in the US", "Gave Black men the right to vote", "Ended the Civil War"], "A",
  "It applied to rebelling states and turned the war into a fight against slavery.",
  {"B": "That's the 13th Amendment (1865).", "C": "That's the 15th Amendment (1870).", "D": "The war ended in 1865."})
Q("us_502", 5, "medium", "What did the Kansas-Nebraska Act (1854) do?", ["Let settlers decide on slavery, repealing the Missouri Compromise line",
  "Banned slavery in all western territories", "Admitted California as a free state", "Required free states to return escaped slaves"], "A",
  "Popular sovereignty led to violence in 'Bleeding Kansas'.",
  {"B": "That's what the Wilmot Proviso proposed; it never passed.", "C": "That's the Compromise of 1850.",
   "D": "That's the Fugitive Slave Act (1850)."})
Q("us_503", 5, "medium", "What did Dred Scott v. Sandford (1857) rule?", ["Black people weren't citizens and Congress couldn't ban slavery in territories",
  "Slavery was unconstitutional everywhere", "Dred Scott was free because he lived in free territory", "Popular sovereignty was required in all territories"], "A",
  "The ruling deepened the sectional crisis.",
  {"B": "It ruled the opposite way.", "C": "The Court ruled he remained enslaved.", "D": "It said Congress couldn't ban slavery at all in territories."})
Q("us_504", 5, "medium", "Which amendment guaranteed equal protection of the laws?", ["14th", "13th", "15th", "19th"], "A",
  "Ratified in 1868; it also defined citizenship.",
  {"B": "The 13th ended slavery.", "C": "The 15th barred voting discrimination by race.", "D": "The 19th gave women the vote."})
Q("us_505", 5, "hard", "What ended Reconstruction?", ["The Compromise of 1877 pulling federal troops from the South", "Ratification of the 15th Amendment",
  "Lincoln's assassination", "Passage of the Homestead Act"], "A",
  "Hayes became president and federal enforcement in the South ended.",
  {"B": "That was during Reconstruction (1870).", "C": "That was in 1865, when Reconstruction was just beginning.",
   "D": "That was 1862, about western land."})

# Period 6
Q("us_601", 6, "easy", "Which industry did Andrew Carnegie dominate?", ["Steel", "Oil", "Railroads", "Banking"], "A",
  "Carnegie Steel used vertical integration to control every stage.",
  {"B": "Oil was John D. Rockefeller's industry.", "C": "Railroads were led by men like Vanderbilt.", "D": "Banking was J.P. Morgan's field."})
Q("us_602", 6, "medium", "What did the Dawes Act (1887) do?", ["Broke up tribal land into individual plots to assimilate Native Americans",
  "Forced Southeastern nations to move west", "Restored tribal self-government", "Ended the Plains Wars by treaty"], "A",
  "Native peoples lost most of their remaining land.",
  {"B": "That's the Indian Removal Act (1830).", "C": "That came with the Indian Reorganization Act (1934).",
   "D": "The Plains Wars ended by military defeat, not this act."})
Q("us_603", 6, "medium", "What did Plessy v. Ferguson (1896) allow?", ["'Separate but equal' segregation", "Integrated public schools",
  "Federal enforcement of Black voting rights", "Equal pay for Black workers"], "A",
  "It was overturned for schools by Brown v. Board (1954).",
  {"B": "That came with Brown v. Board.", "C": "Southern states were stripping Black voting rights then.",
   "D": "The case was about segregated railroad cars."})
Q("us_604", 6, "medium", "What did the Populist Party (1890s) call for?", ["Free silver coinage and government control of railroads",
  "A strict gold standard", "Higher tariffs to protect industry", "Less government involvement in the economy"], "A",
  "Indebted farmers wanted inflation and fair rail rates.",
  {"B": "Populists opposed the gold standard.", "C": "That was the business-friendly Republican position.",
   "D": "Populists wanted more government action."})
Q("us_605", 6, "hard", "What did the Chinese Exclusion Act (1882) do?", ["Banned Chinese laborers from immigrating", "Encouraged Chinese workers to build railroads",
  "Set quotas for all nationalities", "Granted citizenship to Chinese immigrants"], "A",
  "It was the first major US law to ban immigration by nationality.",
  {"B": "Chinese workers built the transcontinental railroad earlier, without this law.", "C": "National quotas came in the 1920s.",
   "D": "It barred Chinese immigrants from citizenship."})

# Period 7
Q("us_701", 7, "easy", "What did the 19th Amendment (1920) do?", ["Gave women the right to vote", "Banned alcohol",
  "Created the federal income tax", "Allowed direct election of senators"], "A",
  "Women's suffrage, after decades of activism.",
  {"B": "That's the 18th Amendment.", "C": "That's the 16th Amendment.", "D": "That's the 17th Amendment."})
Q("us_702", 7, "medium", "What was the New Deal?", ["Franklin Roosevelt's programs for relief, recovery, and reform in the Great Depression",
  "Woodrow Wilson's plan for peace after WWI", "Theodore Roosevelt's program regulating big business", "Lyndon Johnson's War on Poverty"], "A",
  "Programs like Social Security, the WPA, and the FDIC.",
  {"B": "That's the Fourteen Points.", "C": "That's the Square Deal.", "D": "That's the Great Society (1960s)."})
Q("us_703", 7, "medium", "Which muckraker exposed the meatpacking industry?", ["Upton Sinclair", "Ida Tarbell", "Jacob Riis", "Lincoln Steffens"], "A",
  "The Jungle (1906) led to the Meat Inspection Act.",
  {"B": "Tarbell exposed Standard Oil.", "C": "Riis photographed New York tenement poverty.", "D": "Steffens exposed city government corruption."})
Q("us_704", 7, "medium", "Why did the US enter WWII in December 1941?", ["Japan attacked Pearl Harbor", "Germany invaded Poland",
  "A German U-boat sank the Lusitania", "Germany sent the Zimmermann Telegram"], "A",
  "Congress declared war on Japan on December 8, 1941.",
  {"B": "That started the war in Europe in 1939; the US stayed out.", "C": "That was 1915, in WWI.", "D": "That was 1917, in WWI."})
Q("us_705", 7, "hard", "What did Executive Order 9066 (1942) lead to?", ["Incarceration of Japanese Americans", "Desegregation of the armed forces",
  "Lending war supplies to Britain", "A ban on discrimination in defense industries"], "A",
  "About 120,000 people, most of them citizens, were forced into camps.",
  {"B": "That's Executive Order 9981 (1948).", "C": "That's the Lend-Lease Act (1941).", "D": "That's Executive Order 8802 (1941)."})

# Period 8
Q("us_801", 8, "easy", "What was containment?", ["The policy of stopping communism from spreading", "Rolling back communism in Eastern Europe by force",
  "Easing Cold War tensions through talks", "Building up nuclear weapons to threaten massive retaliation"], "A",
  "The core of US Cold War policy, beginning with the Truman Doctrine.",
  {"B": "Rollback was debated but not the main policy.", "C": "That's détente (1970s).", "D": "That's Eisenhower's 'massive retaliation', a strategy within containment."})
Q("us_802", 8, "medium", "What did the Civil Rights Act of 1964 do?", ["Banned discrimination in public accommodations and employment",
  "Removed barriers like literacy tests to voting", "Ended segregated public schools", "Created Medicare and Medicaid"], "A",
  "Signed by Lyndon Johnson after a long filibuster.",
  {"B": "That's the Voting Rights Act (1965).", "C": "That was Brown v. Board (1954).", "D": "Those came in 1965."})
Q("us_803", 8, "medium", "What was the Marshall Plan?", ["US aid to rebuild Western Europe after WWII", "A pledge to aid nations resisting communism, starting with Greece and Turkey",
  "The NATO military alliance", "The airlift of supplies to West Berlin"], "A",
  "Aid aimed to stabilize Europe and keep communism from spreading.",
  {"B": "That's the Truman Doctrine (1947).", "C": "NATO (1949) was a military alliance.", "D": "That's the Berlin Airlift (1948–49)."})
Q("us_804", 8, "medium", "What did the Gulf of Tonkin Resolution (1964) do?", ["Gave Johnson broad power to escalate the Vietnam War",
  "Limited the president's power to send troops", "Ended US involvement in Vietnam", "Began the Korean War"], "A",
  "It allowed escalation without a declaration of war.",
  {"B": "That's the War Powers Act (1973).", "C": "That came with the Paris Peace Accords (1973).", "D": "Korea was 1950."})
Q("us_805", 8, "hard", "What did the Montgomery Bus Boycott (1955–56) achieve?", ["Bus segregation in Montgomery was ruled unconstitutional",
  "The Voting Rights Act passed", "Brown v. Board of Education was decided", "Central High School in Little Rock was integrated"], "A",
  "Browder v. Gayle (1956) ended segregated buses; the boycott made King a national leader.",
  {"B": "That came in 1965 after Selma.", "C": "Brown (1954) came before the boycott.", "D": "That was 1957, a separate event."})

# Period 9
Q("us_901", 9, "easy", "Which president is linked to 'Reaganomics': tax cuts and deregulation?", ["Ronald Reagan", "Jimmy Carter", "Bill Clinton", "Lyndon Johnson"], "A",
  "Supply-side economics in the 1980s.",
  {"B": "Carter came before Reagan and faced stagflation.", "C": "Clinton (1990s) raised top tax rates and balanced the budget.",
   "D": "Johnson expanded government with the Great Society."})
Q("us_902", 9, "medium", "Which event ended the Cold War?", ["The breakup of the Soviet Union in 1991", "The Cuban Missile Crisis",
  "The end of the Vietnam War", "The signing of the SALT I treaty"], "A",
  "The USSR dissolved in December 1991.",
  {"B": "That 1962 crisis raised tensions; the Cold War continued.", "C": "The Vietnam War ended in 1975; the Cold War went on.",
   "D": "SALT I (1972) limited arms during détente."})
Q("us_903", 9, "medium", "What did NAFTA (1994) do?", ["Lowered trade barriers among the US, Canada, and Mexico", "Created a common currency in North America",
  "Raised tariffs to protect US manufacturing", "Created the World Trade Organization"], "A",
  "A free-trade agreement, later replaced by the USMCA.",
  {"B": "NAFTA had no shared currency.", "C": "It lowered tariffs.", "D": "The WTO was founded separately in 1995."})
Q("us_904", 9, "medium", "How did the US respond to the September 11, 2001 attacks?", ["Invaded Afghanistan and passed the Patriot Act",
  "Invaded Iraq the same month", "Withdrew from NATO", "Ended its military presence in the Middle East"], "A",
  "The War on Terror began, with expanded surveillance at home.",
  {"B": "The Iraq invasion came in 2003.", "C": "NATO invoked mutual defense for the first time to support the US.",
   "D": "US military presence grew."})
Q("us_905", 9, "hard", "Which development most changed communication and the economy from the 1990s on?", ["The spread of the internet and digital technology",
  "The growth of television", "The interstate highway system", "The rise of labor unions"], "A",
  "The information revolution reshaped work, media, and culture.",
  {"B": "TV spread in the 1950s.", "C": "Highways were built from the 1950s.", "D": "Union membership declined in this period."})
