"""AP US Government and Politics."""
from _q import maker

SUBJECT = "ap_us_government"
UNITS = {1: "Foundations of American Democracy", 2: "Interactions Among Branches of Government", 3: "Civil Liberties and Civil Rights",
         4: "American Political Ideologies and Beliefs", 5: "Political Participation"}
QUESTIONS = []
Q = maker(QUESTIONS)

Q("gv_101", 1, "easy", "What was a main weakness of the Articles of Confederation?", ["Congress couldn't collect taxes", "The president was too powerful",
  "The national courts were too strong", "States had no power"], "A",
  "Congress had to ask states for money, which often didn't come.", {"B": "There was no president.", "C": "There was no national court system.",
  "D": "States held most of the power."})
Q("gv_102", 1, "medium", "Federalist No. 10 argues that a large republic is the best way to:", ["Control the effects of factions", "Protect states' rights",
  "Create a strong executive", "Guarantee individual rights in a bill of rights"], "A",
  "Madison said many competing factions in a large republic keep any one from dominating.", {"B": "That's an Anti-Federalist concern.",
  "C": "Federalist No. 70 argues for a strong executive.", "D": "Madison focused on factions; Brutus pushed for rights."})
Q("gv_103", 1, "medium", "Which clause lets Congress pass laws needed to carry out its listed powers?", ["Necessary and Proper Clause", "Commerce Clause",
  "Supremacy Clause", "Full Faith and Credit Clause"], "A",
  "The 'elastic clause' supports implied powers.", {"B": "Lets Congress regulate interstate commerce.",
  "C": "Makes federal law supreme over state law.", "D": "States honor each other's public acts."})
Q("gv_104", 1, "medium", "In McCulloch v. Maryland (1819), the Supreme Court ruled that:", ["Congress could create a bank and states couldn't tax it",
  "States could tax federal institutions", "The national bank was unconstitutional", "Segregation was legal"], "A",
  "The Court upheld implied powers and federal supremacy.", {"B": "The Court ruled against Maryland's tax.",
  "C": "The bank was upheld.", "D": "Unrelated case."})
Q("gv_105", 1, "hard", "In United States v. Lopez (1995), the Court struck down a federal gun-free school zone law because:", ["Carrying a gun near a school wasn't economic activity under the Commerce Clause",
  "It violated the Second Amendment", "It was an unfunded mandate", "States had already banned guns"], "A",
  "The Court limited the Commerce Clause, a win for state power.", {"B": "The ruling was about federal power, not the Second Amendment.",
  "C": "That wasn't the reasoning.", "D": "That wasn't the reasoning."})
Q("gv_106", 1, "medium", "Federal money given to states for a broad purpose with few strings is a:", ["Block grant", "Categorical grant", "Mandate", "Earmark"], "A",
  "Block grants give states flexibility.", {"B": "Categorical grants have specific conditions.", "C": "A mandate is a requirement.",
  "D": "An earmark is money for a specific project."})
Q("gv_107", 1, "hard", "Brutus No. 1 warned that the Constitution would:", ["Give the national government too much power over the states",
  "Make the national government too weak", "Lead to a monarchy within a year", "Abolish the states immediately"], "A",
  "Brutus feared the Necessary and Proper and Supremacy Clauses would swallow state power.", {"B": "That was the Federalists' complaint about the Articles.",
  "C": "Not his argument.", "D": "He warned of gradual loss of power, not immediate abolition."})
Q("gv_108", 1, "medium", "What does separation of powers do?", ["Divides government into legislative, executive, and judicial branches",
  "Splits power between national and state governments", "Lets courts overturn laws", "Gives states equal Senate seats"], "A",
  "Each branch has its own job; checks and balances let them limit each other.", {"B": "That's federalism.",
  "C": "That's judicial review.", "D": "That's the Great Compromise."})

Q("gv_201", 2, "easy", "Who must start revenue (tax) bills?", ["The House of Representatives", "The Senate", "The President", "The Supreme Court"], "A",
  "Article I requires revenue bills to begin in the House.", {"B": "The Senate can amend them but not start them.",
  "C": "The President can propose a budget but bills start in Congress.", "D": "Courts don't write laws."})
Q("gv_202", 2, "medium", "How can Congress override a presidential veto?", ["A two-thirds vote in both chambers", "A simple majority in both",
  "A Supreme Court ruling", "A three-fourths vote of the states"], "A",
  "Two-thirds of the House and Senate.", {"B": "That only passes the bill the first time.", "C": "Courts don't override vetoes.",
  "D": "That's for ratifying amendments."})
Q("gv_203", 2, "medium", "In which case did the Supreme Court establish judicial review?", ["Marbury v. Madison", "McCulloch v. Maryland",
  "Baker v. Carr", "Gideon v. Wainwright"], "A",
  "Marbury (1803) let courts strike down unconstitutional laws.", {"B": "Implied powers.", "C": "Redistricting is justiciable.",
  "D": "Right to a lawyer."})
Q("gv_204", 2, "medium", "A senator talks for hours to delay a vote. What is this?", ["A filibuster", "Cloture", "A pocket veto", "Logrolling"], "A",
  "Unlimited debate in the Senate allows filibusters; cloture (60 votes) ends them.", {"B": "Cloture ends a filibuster.",
  "C": "A presidential tool.", "D": "Trading votes."})
Q("gv_205", 2, "hard", "Federalist No. 78 describes the judiciary as the 'least dangerous' branch because it:", ["Has neither the power of the purse nor the sword",
  "Is elected", "Can veto laws", "Controls the military"], "A",
  "Courts rely on the other branches to enforce rulings.", {"B": "Federal judges are appointed.", "C": "That's the President.",
  "D": "That's the executive."})
Q("gv_206", 2, "medium", "Which is an informal power of the president?", ["Executive orders", "Vetoing bills", "Making treaties with Senate approval",
  "Being commander in chief"], "A",
  "Executive orders aren't listed in the Constitution; the others are.", {"B": "Formal (Article I).", "C": "Formal (Article II).",
  "D": "Formal (Article II)."})
Q("gv_207", 2, "hard", "What is the Senate's role in appointing federal judges?", ["Confirm or reject the President's nominees", "Nominate the judges",
  "Elect judges by popular vote", "No role"], "A",
  "Advice and consent: the Senate confirms appointments.", {"B": "The President nominates.", "C": "Federal judges aren't elected.",
  "D": "It has a central role."})
Q("gv_208", 2, "medium", "Congress holds hearings to check how an agency carries out a law. What is this?", ["Oversight", "Pork barrel spending",
  "Gerrymandering", "Judicial activism"], "A",
  "Oversight is how Congress checks the bureaucracy.", {"B": "Spending for home districts.", "C": "Drawing districts for advantage.",
  "D": "Courts making policy."})

Q("gv_301", 3, "easy", "Which amendment protects freedom of speech?", ["First", "Second", "Fourth", "Fifth"], "A",
  "The First Amendment covers speech, religion, press, assembly, and petition.", {"B": "Right to bear arms.",
  "C": "Searches and seizures.", "D": "Self-incrimination, due process."})
Q("gv_302", 3, "medium", "Which case applied the right to a lawyer to state felony trials?", ["Gideon v. Wainwright", "Miranda v. Arizona",
  "Mapp v. Ohio", "Engel v. Vitale"], "A",
  "Gideon (1963) incorporated the Sixth Amendment right to counsel.", {"B": "Police warnings.", "C": "Exclusionary rule.",
  "D": "School prayer."})
Q("gv_303", 3, "medium", "Brown v. Board of Education (1954) ruled that:", ["Segregated public schools violate the Equal Protection Clause",
  "Separate but equal was constitutional", "Affirmative action is required", "Schools may hold prayer"], "A",
  "It overturned Plessy v. Ferguson in public education.", {"B": "That was Plessy (1896).",
  "C": "Not the holding.", "D": "Unrelated."})
Q("gv_304", 3, "medium", "Engel v. Vitale (1962) held that a state-written school prayer violated:", ["The Establishment Clause", "The Free Exercise Clause",
  "The Second Amendment", "The Tenth Amendment"], "A",
  "Government-sponsored prayer establishes religion.", {"B": "Free Exercise protects practicing religion.",
  "C": "Unrelated.", "D": "Unrelated."})
Q("gv_305", 3, "hard", "What is selective incorporation?", ["Applying Bill of Rights protections to the states case by case through the 14th Amendment",
  "Choosing which states join the Union", "Congress picking which laws to enforce", "Applying all rights at once to the states"], "A",
  "The Court has incorporated rights one at a time using the Due Process Clause.", {"B": "Unrelated.",
  "C": "Unrelated.", "D": "It has been piece by piece."})
Q("gv_306", 3, "medium", "Tinker v. Des Moines (1969) protected students who:", ["Wore armbands to protest the Vietnam War", "Prayed at graduation",
  "Were searched without a warrant", "Refused to salute the flag"], "A",
  "Symbolic speech in school is protected unless it substantially disrupts.", {"B": "Not Tinker.", "C": "Not Tinker.",
  "D": "That's West Virginia v. Barnette."})
Q("gv_307", 3, "hard", "In Schenck v. United States (1919), the Court said speech can be limited when it creates:", ["A clear and present danger",
  "Any offense", "Political criticism", "Symbolic protest"], "A",
  "Schenck's wartime leaflets against the draft weren't protected.", {"B": "Offense alone isn't enough.",
  "C": "Political criticism is core protected speech.", "D": "Symbolic speech is generally protected."})
Q("gv_308", 3, "medium", "Which law banned racial discrimination in public accommodations and employment?", ["Civil Rights Act of 1964", "Voting Rights Act of 1965",
  "Title IX", "The 19th Amendment"], "A",
  "The Civil Rights Act of 1964.", {"B": "Targeted voting barriers.", "C": "Sex discrimination in education.",
  "D": "Women's suffrage."})

Q("gv_401", 4, "easy", "How do people mainly learn their political views?", ["Political socialization from family, school, and peers", "Voting",
  "Reading the Constitution only", "Taking civics tests"], "A",
  "Family is usually the biggest early influence.", {"B": "Voting expresses views.", "C": "Too narrow.", "D": "Too narrow."})
Q("gv_402", 4, "medium", "Which view generally favors less government regulation of the economy?", ["Conservative", "Liberal", "Socialist", "Keynesian"], "A",
  "Conservatives typically favor free markets and limited government in economics.", {"B": "Liberals generally favor more regulation.",
  "C": "Favors government ownership.", "D": "Favors government spending to manage the economy."})
Q("gv_403", 4, "medium", "What makes a poll's sample representative?", ["Random selection from the population", "A large sample alone",
  "Only people who volunteer", "Asking leading questions"], "A",
  "Randomness gives everyone a fair chance to be picked.", {"B": "Size helps precision, not bias.", "C": "Self-selected samples are biased.",
  "D": "That creates bias."})
Q("gv_404", 4, "medium", "A libertarian would most likely support:", ["Minimal government in both economic and social life", "High taxes and regulation",
  "Government control of speech", "A large military draft"], "A",
  "Libertarians favor individual liberty in both areas.", {"B": "Opposite.", "C": "Opposite.", "D": "Opposite."})
Q("gv_405", 4, "hard", "The Federal Reserve lowers interest rates to fight a recession. What kind of policy is this?", ["Monetary policy", "Fiscal policy",
  "Trade policy", "Regulatory policy"], "A",
  "The Fed controls money and interest rates.", {"B": "Taxing and spending by Congress.",
  "C": "Tariffs and agreements.", "D": "Rules on businesses."})

Q("gv_501", 5, "easy", "Which amendment lowered the voting age to 18?", ["26th", "19th", "15th", "24th"], "A",
  "Ratified in 1971.", {"B": "Women's suffrage.", "C": "Race.", "D": "Banned poll taxes."})
Q("gv_502", 5, "medium", "What do political action committees (PACs) do?", ["Raise and spend money for candidates", "Run elections",
  "Write laws", "Count votes"], "A",
  "PACs collect contributions and donate within legal limits.", {"B": "States run elections.", "C": "Congress writes laws.",
  "D": "Election officials count votes."})
Q("gv_503", 5, "medium", "Citizens United v. FEC (2010) ruled that:", ["Corporations and unions can spend unlimited money on independent political ads",
  "PACs are illegal", "Campaign donations must be public", "Candidates can't self-fund"], "A",
  "The Court treated independent spending as protected speech.", {"B": "Not the holding.", "C": "Not the holding.",
  "D": "Not the holding."})
Q("gv_504", 5, "medium", "Drawing district lines to favor one party is:", ["Gerrymandering", "Reapportionment", "Redistricting by population only", "Filibustering"], "A",
  "Packing and cracking voters gives a party an advantage.", {"B": "Reassigning seats among states after the census.",
  "C": "Redrawing lines for equal population isn't gerrymandering itself.", "D": "A Senate tactic."})
Q("gv_505", 5, "hard", "Why do winner-take-all elections tend to produce two major parties?", ["Third parties rarely win seats, so voters avoid 'wasting' votes",
  "The Constitution limits parties to two", "Third parties are illegal", "Proportional representation is used"], "A",
  "Duverger's law: single-member districts discourage third parties.", {"B": "The Constitution doesn't mention parties.",
  "C": "They're legal.", "D": "The US mostly doesn't use it."})
Q("gv_506", 5, "medium", "Which group is most likely to vote?", ["Older, more educated citizens", "Young adults", "Non-registered citizens", "People who moved recently"], "A",
  "Age and education strongly predict turnout.", {"B": "Lowest turnout.", "C": "Can't vote without registering.", "D": "Moving lowers turnout."})
Q("gv_507", 5, "hard", "The media decide which issues get attention. What is this function?", ["Agenda setting", "Linkage institution", "Horse-race journalism", "Watchdog"], "A",
  "By choosing coverage, the media shape what people think about.", {"B": "Media are linkage institutions, but this function is agenda setting.",
  "C": "Covering who's ahead.", "D": "Exposing wrongdoing."})
Q("gv_508", 5, "medium", "A primary where only registered party members can vote is:", ["A closed primary", "An open primary", "A caucus", "A general election"], "A",
  "Closed primaries limit voting to party members.", {"B": "Any voter can choose a party's ballot.",
  "C": "Meetings, not a ballot vote.", "D": "Between parties' nominees."})
