"""AP English Language and Composition. Units follow the course's four big ideas. Every passage is original to AEE."""
from _q import maker

SUBJECT = "ap_english_language"
UNITS = {1: "Rhetorical Situation", 2: "Claims and Evidence", 3: "Reasoning and Organization", 4: "Style"}
QUESTIONS = []
Q = maker(QUESTIONS)

P1 = ("A principal writes to parents: \"Last week, three students were nearly hit by cars in the pickup line. "
      "Starting Monday, all drop-offs will move to the back lot. I know this adds a few minutes to your morning. "
      "I'm asking for those minutes because I will not wait for a fourth near miss.\"")
Q("el_101", 1, "easy", P1 + "\n\nWhat is the exigence (the event that prompted this letter)?", ["Students were nearly hit by cars in the pickup line",
  "Parents asked for a longer school day", "The back lot was newly paved", "A new principal was hired"], "A",
  "The exigence is the problem that sparks the writing: the near misses.",
  {"B": "Nothing in the letter mentions a longer school day.", "C": "The back lot is the solution, not the cause.",
   "D": "The letter never mentions a new hire."})
Q("el_102", 1, "medium", P1 + "\n\nWhy does the principal admit the change 'adds a few minutes to your morning'?", ["To show she understands parents' concerns before asking for cooperation",
  "To argue that the change is a bad idea", "To blame parents for the problem", "To change the subject"], "A",
  "Acknowledging the cost builds trust with the audience before the request.",
  {"B": "She supports the change.", "C": "She doesn't blame parents.", "D": "It's directly tied to her request."})
Q("el_103", 1, "medium", "A scientist writes about a new vaccine for a newspaper read by the general public. Which choice best fits her audience?",
  ["Explaining technical terms in plain language", "Using as much jargon as possible", "Leaving out all evidence", "Writing only in formulas"], "A",
  "A general audience needs clear explanations of specialized ideas.",
  {"B": "Jargon would lose readers without training.", "C": "Readers still need reasons to believe her.", "D": "Formulas wouldn't reach a general audience."})
Q("el_104", 1, "medium", "What is a writer's purpose?", ["What the writer wants the audience to think, feel, or do", "The topic of the text",
  "The length of the text", "Where the text was published"], "A",
  "Purpose is the goal; the topic is just the subject.",
  {"B": "Topic is what it's about, not what it aims to do.", "C": "Length doesn't define purpose.", "D": "Publication is context, not purpose."})
Q("el_105", 1, "hard", "A speaker opens a talk to farmers with: 'I grew up baling hay before sunrise, same as many of you.' What is she building?",
  ["Ethos, through shared experience", "Logos, through statistics", "Pathos, through fear", "A counterargument"], "A",
  "Showing common ground makes her more credible to this audience.",
  {"B": "No numbers or logic are offered.", "C": "Nothing frightening is described.", "D": "She isn't answering an opposing view."})
P2 = ("From an editorial: \"Our city spends more on parking enforcement than on its libraries. A library card costs nothing; a parking ticket costs $45. "
      "One of these builds a city's future. We should fund it like we mean it.\"")
Q("el_106", 1, "medium", P2 + "\n\nWho is the most likely intended audience?", ["City residents and officials who decide the budget", "Librarians in other countries",
  "Parking enforcement officers only", "Children learning to read"], "A",
  "The call to 'fund it' aims at people who influence city spending.",
  {"B": "The editorial is about 'our city'.", "C": "It's aimed at budget decisions, not officers.", "D": "The argument is about public funding."})
Q("el_107", 1, "hard", P2 + "\n\nWhat is the effect of the contrast between the free library card and the $45 ticket?", ["It highlights the city's misplaced priorities",
  "It proves libraries make money", "It argues parking tickets are too cheap", "It shows libraries are unpopular"], "A",
  "Placing the two side by side makes the funding gap feel absurd.",
  {"B": "The point is about values, not revenue.", "C": "The writer isn't asking for higher fines.", "D": "Nothing suggests libraries are unpopular."})
Q("el_108", 1, "easy", "Which appeal relies mainly on the audience's emotions?", ["Pathos", "Logos", "Ethos", "Kairos"], "A",
  "Pathos appeals to feelings like sympathy, fear, or hope.",
  {"B": "Logos appeals to reason and evidence.", "C": "Ethos appeals to the writer's credibility.", "D": "Kairos is about timing: the right moment."})

P3 = ("\"Teenagers need more sleep than adults, and early school start times rob them of it. A national study found that students at schools starting "
      "after 8:30 a.m. slept about 45 minutes more per night. Schools should push their start times later.\"")
Q("el_201", 2, "easy", P3 + "\n\nWhat is the writer's main claim?", ["Schools should start later", "Teenagers sleep too much",
  "A national study was conducted", "Adults need more sleep than teens"], "A",
  "The final sentence states the position the rest supports.",
  {"B": "The writer argues teens need more sleep.", "C": "That's evidence, not the claim.", "D": "The passage says the opposite."})
Q("el_202", 2, "medium", P3 + "\n\nWhat kind of evidence does the writer use?", ["Statistical data from a study", "A personal anecdote",
  "An expert's opinion only", "A historical example"], "A",
  "The '45 minutes more per night' figure comes from a study.",
  {"B": "No personal story is told.", "C": "The support is data, not one person's view.", "D": "No past event is cited."})
Q("el_203", 2, "medium", "Which revision adds a useful qualifier to: 'Homework is useless'?", ["'Homework is often less useful for young children than for teens'",
  "'Homework is completely and totally useless'", "'Homework is useless, period'", "'Everyone agrees homework is useless'"], "A",
  "Qualifiers limit a claim to what the evidence can support.",
  {"B": "That makes the claim more extreme.", "C": "That rules out any limits.", "D": "That adds an unsupported claim about everyone."})
Q("el_204", 2, "hard", "A writer supports a claim about city parks with one friend's experience. What is the main weakness?", ["One anecdote may not represent most people",
  "Anecdotes are never allowed", "The friend is too old", "Parks can't be studied"], "A",
  "A single story is vivid but too narrow to prove a general claim.",
  {"B": "Anecdotes can help, if backed by more evidence.", "C": "Age isn't the issue.", "D": "Parks can be studied."})
Q("el_205", 2, "medium", "What does commentary do in an argument?", ["Explains how the evidence supports the claim", "Repeats the evidence word for word",
  "Lists sources at the end", "Introduces an unrelated topic"], "A",
  "Evidence doesn't speak for itself; commentary connects it to the claim.",
  {"B": "Repeating adds nothing.", "C": "That's a citation list.", "D": "That breaks the argument's focus."})
Q("el_206", 2, "medium", "Which sentence is a debatable claim rather than a fact?", ["Cities should ban gas-powered leaf blowers",
  "Leaf blowers can reach 90 decibels", "Some cities have passed leaf blower rules", "Leaf blowers use gas or electricity"], "A",
  "A claim is something reasonable people could disagree with.",
  {"B": "That's a measurable fact.", "C": "That's a verifiable fact.", "D": "That's a fact."})
Q("el_207", 2, "hard", "A writer says: 'Some argue uniforms limit self-expression. Yet students still choose their words, art, and ideas.' What is this move?",
  ["Acknowledging and rebutting a counterargument", "Changing the topic", "Stating a thesis for the first time", "Citing a statistic"], "A",
  "She names the opposing view, then answers it.",
  {"B": "It stays on uniforms.", "C": "It responds to an objection.", "D": "No numbers are given."})
Q("el_208", 2, "medium", "Which source would be most credible for a claim about rising sea levels?", ["A NASA report using satellite measurements",
  "An anonymous social media post", "A beach resort's advertisement", "A novel set on an island"], "A",
  "It's expert, data-based, and not trying to sell something.",
  {"B": "No author or evidence can be checked.", "C": "It has a reason to shape the message.", "D": "Fiction isn't evidence."})

P4 = ("\"First, consider cost: buses carry forty people for the price of one car's fuel. Next, consider space: one bus takes the road room of three cars. "
      "Finally, consider time: dedicated bus lanes now beat car commutes downtown. The case for buses is not sentimental. It is arithmetic.\"")
Q("el_301", 3, "easy", P4 + "\n\nHow is the passage organized?", ["As a list of reasons, each signaled by a transition", "As a story told in order",
  "As a comparison of two cities", "As a problem and then no solution"], "A",
  "'First', 'Next', and 'Finally' mark three reasons in sequence.",
  {"B": "No story is told.", "C": "It compares buses and cars, not cities.", "D": "Buses are the solution offered."})
Q("el_302", 3, "medium", P4 + "\n\nWhat is the function of the last two sentences?", ["They sum up the reasons as a matter of logic, not feeling",
  "They introduce a new counterargument", "They change the topic to trains", "They admit buses are slower"], "A",
  "They frame the earlier reasons as plain math.",
  {"B": "No opposing view appears.", "C": "Trains aren't mentioned.", "D": "The passage says buses are faster downtown."})
Q("el_303", 3, "medium", "Which transition best shows a contrast?", ["However", "Furthermore", "For example", "As a result"], "A",
  "'However' signals that what follows pushes against what came before.",
  {"B": "That adds a similar point.", "C": "That introduces an illustration.", "D": "That shows a cause and effect."})
Q("el_304", 3, "hard", "A writer compares a school without counselors to 'a hospital without nurses.' What reasoning is this?", ["Argument by analogy",
  "Statistical reasoning", "Appeal to tradition", "Circular reasoning"], "A",
  "It reasons that two situations are alike, so the same judgment applies.",
  {"B": "No numbers are used.", "C": "It doesn't argue 'it's always been this way'.", "D": "It doesn't assume its own conclusion."})
Q("el_305", 3, "medium", "'We should trust this plan because it is trustworthy.' What flaw is this?", ["Circular reasoning", "Ad hominem", "False dilemma", "Slippery slope"], "A",
  "The conclusion is used as its own reason.",
  {"B": "That attacks a person, not the idea.", "C": "That offers only two options.", "D": "That predicts a chain of disasters."})
Q("el_306", 3, "medium", "'Either we ban phones in class or students will never learn again.' What flaw is this?", ["False dilemma", "Hasty generalization",
  "Appeal to authority", "Red herring"], "A",
  "It pretends only two extreme options exist.",
  {"B": "That draws a big conclusion from too little evidence.", "C": "That leans only on someone's status.",
   "D": "That distracts with an unrelated point."})
Q("el_307", 3, "hard", "An essay begins with a vivid story of one family losing their home to a flood, then turns to statistics. What is the effect of this order?",
  ["The story makes readers care before the data shows the scale", "The data is less important than the story",
   "The story contradicts the data", "The order has no effect"], "A",
  "Opening with a human example draws readers in; the numbers then broaden it.",
  {"B": "Both matter; the order sets them up.", "C": "They support each other.", "D": "Order shapes how readers respond."})
Q("el_308", 3, "medium", "Where does a writer usually place the thesis in a traditional argumentative essay?", ["Near the end of the introduction",
  "Only in the conclusion", "In a footnote", "Halfway through the second body paragraph"], "A",
  "Readers expect to know the position early so they can follow the support.",
  {"B": "Some essays delay it, but the usual spot is the introduction.", "C": "Footnotes hold sources, not theses.",
   "D": "That's too late for most readers."})

P5 = ("\"The factory did not close. It was hollowed out—one shift, then another, then the lights in the east wing—until the town woke one morning "
      "to find it had been living beside an empty building for years.\"")
Q("el_401", 4, "medium", P5 + "\n\nWhat is the effect of the dashes?", ["They set off a list that shows the slow, step-by-step decline",
  "They show the factory closed suddenly", "They introduce a quotation", "They mark a change of speaker"], "A",
  "The interrupted list mimics the gradual loss.",
  {"B": "The passage stresses how gradual it was.", "C": "No one is quoted.", "D": "There's only one voice."})
Q("el_402", 4, "medium", P5 + "\n\nWhat does the word 'hollowed' suggest?", ["Something emptied from the inside while looking whole outside",
  "Something rebuilt stronger", "Something loud and violent", "Something growing"], "A",
  "The diction stresses an invisible, inner loss.",
  {"B": "It suggests loss, not renewal.", "C": "The decline is quiet.", "D": "It describes shrinking."})
Q("el_403", 4, "easy", "'We will not give up. We will not slow down. We will not be silent.' What device is this?", ["Anaphora", "Simile", "Hyperbole", "Understatement"], "A",
  "Repeating the opening words of successive sentences builds force.",
  {"B": "No 'like' or 'as' comparison.", "C": "It's not exaggeration.", "D": "It's emphatic, not downplayed."})
Q("el_404", 4, "medium", "A writer calls a crowded subway 'a little cozy.' What device is this?", ["Understatement", "Hyperbole", "Alliteration", "Anaphora"], "A",
  "Downplaying the crowding creates irony or humor.",
  {"B": "Hyperbole exaggerates; this does the opposite.", "C": "No repeated starting sounds.", "D": "No repeated opening words."})
Q("el_405", 4, "hard", "'Ask not whether we can afford to act; ask whether we can afford not to.' What is the main structure?", ["Antithesis: contrasting ideas in parallel form",
  "A simple list", "A rhetorical question answered by a statistic", "A flashback"], "A",
  "Two balanced clauses set opposites against each other.",
  {"B": "It's two contrasted parts, not a list.", "C": "No statistic appears.", "D": "There's no shift in time."})
Q("el_406", 4, "medium", "Which word gives the most negative connotation to someone who saves money carefully?", ["Stingy", "Thrifty", "Frugal", "Economical"], "A",
  "All mean careful with money, but 'stingy' implies selfishness.",
  {"B": "'Thrifty' sounds positive.", "C": "'Frugal' is neutral to positive.", "D": "'Economical' is neutral."})
Q("el_407", 4, "hard", "Why might a writer end a paragraph with a short sentence after several long ones?", ["To give the point extra emphasis",
  "To confuse the reader", "To start a new topic mid-thought", "Because long sentences are wrong"], "A",
  "A sudden short sentence stands out and lands the point.",
  {"B": "The goal is emphasis, not confusion.", "C": "It usually caps the current point.", "D": "Varying length is a choice, not a rule."})
Q("el_408", 4, "medium", "A writer asks, 'Who among us has never made a mistake?' What is this?", ["A rhetorical question", "A thesis statement",
  "A citation", "A counterclaim"], "A",
  "It expects no answer; it leads readers to agree.",
  {"B": "It doesn't state the main argument.", "C": "It cites no source.", "D": "It doesn't voice an opposing view."})
