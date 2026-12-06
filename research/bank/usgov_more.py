"""AP US Government, unit 4 questions 6–8."""
from _q import maker

SUBJECT = "ap_us_government"
QUESTIONS = []
Q = maker(QUESTIONS)

Q("gv_406", 4, "medium", "What most strongly shapes a young person's party identification?", ["Their family", "Their teachers", "Their friends", "News media"], "A",
  "Family is usually the earliest and strongest influence on party identification.",
  {"B": "Schools shape civic knowledge, but family shapes party more.", "C": "Peers matter more later; family comes first.",
   "D": "Media influence views, but family shapes party loyalty most."})
Q("gv_407", 4, "medium", "Keynesian economists argue that in a recession the government should:", ["Increase spending or cut taxes to boost demand",
  "Cut spending to balance the budget", "Raise taxes", "Do nothing"], "A",
  "They see falling demand as the problem to fix.",
  {"B": "That would shrink demand further.", "C": "That would shrink demand.", "D": "They favor active policy."})
Q("gv_408", 4, "hard", "A tracking poll is:", ["A poll repeated over time to follow changes in opinion", "A poll of voters leaving the polls",
  "A poll with a leading question", "A one-time poll of a small group"], "A",
  "Campaigns use it to watch support rise or fall.",
  {"B": "That's an exit poll.", "C": "That's a push poll or biased question.", "D": "A tracking poll repeats over time."})
