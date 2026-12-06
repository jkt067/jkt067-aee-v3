"""AP Macroeconomics, questions 6–8 per unit."""
from _q import maker

SUBJECT = "ap_economics_macro"
QUESTIONS = []
Q = maker(QUESTIONS)

Q("ma_106", 1, "medium", "What is scarcity?", ["Limited resources can't meet unlimited wants", "A shortage caused by a price ceiling",
  "A lack of money in the economy", "Only goods that are rare, like diamonds"], "A",
  "Every economy faces scarcity, which forces choices.",
  {"B": "A shortage is temporary; scarcity is permanent.", "C": "Money isn't the scarce thing; resources are.",
   "D": "Even common goods are scarce in the economic sense."})
Q("ma_107", 1, "medium", "A new technology only helps make computers. What happens to a PPC with computers on one axis and food on the other?", ["It pivots outward along the computer axis",
  "It shifts outward evenly", "It shifts inward", "The economy moves along the curve"], "A",
  "Only the maximum number of computers rises; the food intercept stays.",
  {"B": "That would need better technology for both goods.", "C": "Better technology expands output.",
   "D": "Better technology moves the curve itself."})
Q("ma_108", 1, "hard", "Country A can make 10 cloth and Country B can make 6 with the same resources. What does A have in cloth?", ["An absolute advantage",
  "A comparative advantage for sure", "No advantage", "A trade deficit"], "A",
  "Absolute advantage means making more with the same resources. Comparative advantage needs opportunity costs.",
  {"B": "You need opportunity costs to know comparative advantage.", "C": "A makes more, so it has an absolute advantage.",
   "D": "Production numbers don't show trade balances."})

Q("ma_206", 2, "medium", "150 adults are in the labor force out of 250 adults. What is the labor force participation rate?", ["60%", "40%", "167%", "6%"], "A",
  "150/250 = 60%.", {"B": "That's the share not in the labor force.", "C": "That's 250/150, upside down.", "D": "Recheck: 150/250 is 0.6, or 60%."},
  check="100*150/250")
Q("ma_207", 2, "medium", "C = 500, I = 100, G = 200, exports = 50, imports = 80. What is GDP?", ["770", "930", "800", "850"], "A",
  "GDP = C + I + G + (X − M) = 500 + 100 + 200 − 30 = 770.", {"B": "Imports are subtracted, not added.",
  "C": "That ignores net exports' −30.", "D": "That adds exports but forgets to subtract imports."},
  check="500+100+200+(50-80)")
Q("ma_208", 2, "hard", "Inflation turns out much higher than expected. Who gains?", ["Borrowers with fixed-rate loans", "Lenders with fixed-rate loans",
  "Savers holding cash", "People on fixed pensions"], "A",
  "They repay with dollars worth less than the ones they borrowed.",
  {"B": "Lenders get repaid in cheaper dollars.", "C": "Cash loses buying power.", "D": "Fixed incomes buy less."})

Q("ma_306", 3, "medium", "The economy has a recessionary gap. Which fiscal policy fits?", ["Raise government spending or cut taxes",
  "Raise taxes", "Cut government spending", "Sell government bonds by the Fed"], "A",
  "Expansionary fiscal policy shifts AD right to close the gap.",
  {"B": "That shrinks AD.", "C": "That shrinks AD.", "D": "That's contractionary monetary policy."})
Q("ma_307", 3, "medium", "Government raises spending by $10 billion and taxes by $10 billion. What is the most GDP changes?", ["Up $10 billion",
  "No change", "Down $10 billion", "Up $40 billion"], "A",
  "The balanced-budget multiplier is 1.", {"B": "The spending multiplier is bigger than the tax multiplier.",
  "C": "The spending effect outweighs the tax effect.", "D": "The effects partly cancel."})
Q("ma_308", 3, "hard", "Which is an automatic stabilizer?", ["Unemployment benefits", "A new highway bill", "A one-time stimulus check", "The Fed cutting rates"], "A",
  "Payments rise on their own in recessions without new laws.",
  {"B": "That needs Congress to act.", "C": "That needs new legislation.", "D": "That's discretionary monetary policy."})

Q("ma_406", 4, "medium", "Prices in a store are listed in dollars. Which function of money is this?", ["Unit of account", "Medium of exchange", "Store of value", "Barter"], "A",
  "Money gives a common measure of value.", {"B": "That's using money to buy things.",
  "C": "That's saving money for later.", "D": "Barter is trading without money."})
Q("ma_407", 4, "medium", "The Fed raises the discount rate. What kind of policy is this?", ["Contractionary monetary policy", "Expansionary monetary policy",
  "Expansionary fiscal policy", "Contractionary fiscal policy"], "A",
  "Borrowing reserves costs more, so banks lend less.", {"B": "Expansionary policy would lower it.",
  "C": "Fiscal policy is taxes and spending.", "D": "The Fed doesn't do fiscal policy."})
Q("ma_408", 4, "hard", "Market interest rates rise. What happens to the price of existing bonds?", ["It falls", "It rises", "It stays the same", "It doubles"], "A",
  "Older bonds pay less than new ones, so buyers pay less for them.",
  {"B": "Bond prices and rates move opposite.", "C": "Their value changes with rates.", "D": "They lose value."})

Q("ma_506", 5, "medium", "What is the difference between the deficit and the debt?", ["The deficit is one year's shortfall; the debt is the total owed",
  "They mean the same thing", "The debt is one year; the deficit is the total", "The deficit is money other countries owe"], "A",
  "Each year's deficits add to the debt.", {"B": "One is a yearly flow, the other a total.", "C": "That's reversed.",
  "D": "That's not what either term means."})
Q("ma_507", 5, "medium", "Supply-side economists argue that lower marginal tax rates will:", ["Increase incentives to work and invest, shifting LRAS right",
  "Lower aggregate supply", "Have no effect on output", "Only raise inflation"], "A",
  "They focus on growing productive capacity.", {"B": "They argue the opposite.", "C": "They argue output grows.",
  "D": "They argue supply grows, easing inflation."})
Q("ma_508", 5, "hard", "In the long run, a big increase in the money supply mainly changes:", ["The price level", "Real GDP", "The natural rate of unemployment", "Population"], "A",
  "Money is neutral in the long run: output returns to potential and prices rise.",
  {"B": "Real output returns to potential.", "C": "Money doesn't change the natural rate.", "D": "Unrelated."})

Q("ma_606", 6, "medium", "In the balance of payments, the current account and the financial account together sum to about:", ["Zero", "GDP",
  "The national debt", "Net exports"], "A",
  "A deficit in one is matched by a surplus in the other.", {"B": "They aren't measures of output.",
  "C": "Unrelated.", "D": "Net exports are only part of the current account."})
Q("ma_607", 6, "medium", "A country's currency appreciates. What happens to its net exports?", ["They fall", "They rise", "They stay the same", "They become zero"], "A",
  "Its exports cost more abroad and imports cost less at home.",
  {"B": "Appreciation makes exports less competitive.", "C": "Prices change, so trade changes.", "D": "Trade continues."})
Q("ma_608", 6, "hard", "Foreigners buy many US government bonds. Where does this show up?", ["As an inflow in the US financial account",
  "As a US export in the current account", "As a US import", "It isn't recorded"], "A",
  "Buying assets is a capital flow, recorded in the financial account.",
  {"B": "Bonds aren't goods or services.", "C": "It's an asset purchase, not an import.", "D": "All international transactions are recorded."})

MICRO = []
QM = maker(MICRO)
QM("mi_106", 1, "medium", "You paid $20 for a movie ticket and the movie is bad. What should you consider when deciding whether to stay?", ["Only the future costs and benefits",
  "The $20 you already paid", "How much the theater spent on the movie", "What your friends paid"], "A",
  "The $20 is a sunk cost: you can't get it back either way.",
  {"B": "Sunk costs shouldn't affect the decision.", "C": "Unrelated to your choice.", "D": "Unrelated to your choice."})
QM("mi_107", 1, "medium", "Why do countries gain from specializing by comparative advantage?", ["Total output rises, so both can consume more",
  "One country gets everything", "Prices always rise", "Trade becomes unnecessary"], "A",
  "Each makes what it gives up least to make, then trades.",
  {"B": "Both countries gain.", "C": "Specialization usually lowers costs.", "D": "Specialization depends on trade."})
QM("mi_108", 1, "hard", "MU_x/P_x is greater than MU_y/P_y. What should a utility-maximizing consumer do?", ["Buy more x and less y",
  "Buy more y and less x", "Keep buying the same amounts", "Stop buying both"], "A",
  "Shift spending toward the good with more utility per dollar until they're equal.",
  {"B": "y gives less per dollar.", "C": "The ratios aren't equal yet.", "D": "Both still give utility."})
QM("mi_207", 2, "medium", "A minimum wage is set above the equilibrium wage in a competitive market. What happens?", ["A surplus of labor (unemployment)",
  "A shortage of labor", "No effect", "Wages fall"], "A",
  "A binding price floor leaves more people wanting jobs than there are jobs.",
  {"B": "Shortages come from ceilings below equilibrium.", "C": "A binding floor changes the market.", "D": "The floor stops wages from falling."})
QM("mi_208", 2, "hard", "Demand is elastic. A firm cuts its price. What happens to total revenue?", ["It rises", "It falls", "It stays the same", "It becomes zero"], "A",
  "Quantity rises by a bigger percent than price falls.",
  {"B": "That's for inelastic demand.", "C": "That's unit elastic.", "D": "Sales continue."})
QM("mi_306", 3, "medium", "Adding more workers to a fixed-size kitchen eventually makes each new worker add less output. What is this?", ["Diminishing marginal returns",
  "Economies of scale", "Increasing returns", "Constant returns to scale"], "A",
  "With a fixed input, marginal product eventually falls.",
  {"B": "That's a long-run effect of growing everything.", "C": "Output per worker is falling, not rising.",
   "D": "That's about scaling all inputs together."})
QM("mi_307", 3, "medium", "As output rises, what happens to average fixed cost?", ["It falls", "It rises", "It stays constant", "It equals marginal cost"], "A",
  "The same fixed cost is spread over more units.", {"B": "Fixed costs don't grow with output.",
  "C": "The total stays fixed, but the average per unit shrinks.", "D": "Unrelated."})
QM("mi_308", 3, "hard", "A firm sells 100 units at $10 and its ATC is $8. What is its profit?", ["$200", "$1,000", "$800", "$2"], "A",
  "Profit = (P − ATC) × Q = 2 × 100 = $200.", {"B": "That's total revenue.", "C": "That's total cost.", "D": "That's profit per unit."},
  check="(10-8)*100")
QM("mi_406", 4, "medium", "Why does a monopoly create deadweight loss?", ["It produces less than the efficient quantity", "It produces too much",
  "It charges a price equal to MC", "It earns zero profit"], "A",
  "It restricts output to where MR = MC, below where P = MC.",
  {"B": "Monopolies under-produce.", "C": "Monopolies charge P > MC.", "D": "Monopolies can keep profits."})
QM("mi_407", 4, "medium", "What best describes an oligopoly?", ["A few firms whose decisions depend on each other", "Many firms selling identical goods",
  "One firm with no close substitutes", "Many firms selling slightly different goods"], "A",
  "Interdependence is why game theory fits oligopoly.", {"B": "That's perfect competition.", "C": "That's monopoly.",
  "D": "That's monopolistic competition."})
QM("mi_408", 4, "hard", "Regulators set a natural monopoly's price at average total cost. What does this give the firm?", ["A fair return (zero economic profit)",
  "Large economic profit", "Losses that need a subsidy", "The socially optimal price"], "A",
  "P = ATC covers all costs including normal profit.", {"B": "Profit is zero at P = ATC.",
  "C": "Losses happen at P = MC for a natural monopoly.", "D": "The socially optimal price is P = MC."})
QM("mi_506", 5, "medium", "The 3rd worker's MRP is $70 and the wage is $80. Should the firm hire her?", ["No, she adds less revenue than she costs",
  "Yes, every worker adds revenue", "Yes, if the 2nd worker was hired", "Only if the price falls"], "A",
  "Hire only while MRP ≥ wage.", {"B": "Adding revenue isn't enough if cost is higher.", "C": "Each hire is judged at the margin.",
  "D": "A lower price would lower MRP further."})
QM("mi_507", 5, "medium", "The price of the good workers make rises. What happens to demand for those workers?", ["It increases", "It decreases",
  "It stays the same", "It becomes perfectly elastic"], "A",
  "MRP = MP × P rises, so firms want more workers.", {"B": "Higher prices raise MRP.", "C": "MRP changed, so demand shifts.",
  "D": "Unrelated."})
QM("mi_508", 5, "hard", "Which factor would shift the supply of nurses to the right?", ["More people completing nursing programs",
  "A rise in nurses' wages", "Higher demand for hospital care", "Fewer people training as nurses"], "A",
  "More qualified workers at every wage shifts supply right.", {"B": "That's a move along the supply curve.",
  "C": "That shifts demand.", "D": "That shifts supply left."})
QM("mi_606", 6, "medium", "People enjoy a public fireworks show without paying. What is this?", ["The free-rider problem", "A negative externality",
  "Price discrimination", "Diminishing returns"], "A",
  "Nonexcludable goods let people benefit without paying, so markets underprovide them.",
  {"B": "Nobody is harmed.", "C": "Nobody is charged at all.", "D": "Unrelated."})
QM("mi_607", 6, "medium", "In a progressive tax system:", ["The tax rate rises as income rises", "Everyone pays the same rate",
  "The tax rate falls as income rises", "Only businesses pay"], "A",
  "Higher earners pay a larger share of income.", {"B": "That's proportional (flat).", "C": "That's regressive.", "D": "Unrelated."})
QM("mi_608", 6, "hard", "A Pigouvian tax on pollution is set best at:", ["The marginal external cost at the efficient quantity",
  "Zero", "The firm's total profit", "The market price"], "A",
  "It makes the firm face the full social cost.", {"B": "Then the externality remains.", "C": "Unrelated to the harm.", "D": "Unrelated to the harm."})
