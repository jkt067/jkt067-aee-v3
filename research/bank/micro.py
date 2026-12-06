"""AP Microeconomics."""
from _q import maker

SUBJECT = "ap_economics_micro"
UNITS = {1: "Basic Economic Concepts", 2: "Supply and Demand", 3: "Production, Cost, and the Perfect Competition Model",
         4: "Imperfect Competition", 5: "Factor Markets", 6: "Market Failure and the Role of Government"}
QUESTIONS = []
Q = maker(QUESTIONS)

Q("mi_101", 1, "easy", "When should a rational person do one more unit of an activity?", ["When its marginal benefit is at least its marginal cost",
  "When its total benefit is positive", "When its average cost is falling", "Never past the first unit"], "A",
  "Decisions happen at the margin: keep going while the extra benefit covers the extra cost.",
  {"B": "Total benefit can be positive while the extra unit isn't worth it.", "C": "Average cost isn't the decision rule.",
   "D": "More is worth it as long as MB ≥ MC."})
Q("mi_102", 1, "medium", "Good A: MU = 20, price $4. Good B: MU = 30, price $5. To maximize utility, what should the consumer do?",
  ["Buy more of B", "Buy more of A", "Keep the same mix", "Buy only A"], "A",
  "MU per dollar: A gives 5, B gives 6. Spend the next dollar where it does more: B.",
  {"B": "A gives less utility per dollar (5 vs 6).", "C": "MU per dollar isn't equal yet.", "D": "B gives more per dollar."})
Q("mi_103", 1, "medium", "The first slice of pizza is great, the third less so. What is that called?", ["Diminishing marginal utility",
  "Increasing marginal utility", "Opportunity cost", "Economies of scale"], "A",
  "Each extra unit adds less satisfaction than the one before.", {"B": "It's going down, not up.",
  "C": "That's what you give up.", "D": "That's about production costs."})
Q("mi_104", 1, "medium", "The marginal utility of the 1st, 2nd, and 3rd slice is 10, 8, and 5. What is the total utility of 3 slices?", ["23", "5", "8", "7.67"], "A",
  "Total = 10 + 8 + 5 = 23.", {"B": "That's the 3rd slice's marginal utility.", "C": "That's the 2nd slice's.", "D": "That's the average."},
  check="10+8+5")
Q("mi_105", 1, "hard", "A firm earns $100,000 in revenue, pays $60,000 in explicit costs, and the owner gave up a $50,000 salary. What is its economic profit?",
  ["−$10,000", "$40,000", "$90,000", "$50,000"], "A",
  "Economic profit = revenue − explicit − implicit = 100,000 − 60,000 − 50,000 = −$10,000.",
  {"B": "That's accounting profit; subtract the implicit cost too.", "C": "Subtract the explicit costs.", "D": "That's the implicit cost."},
  check="100000-60000-50000")

Q("mi_201", 2, "easy", "The price of coffee rises. What happens to demand for tea, a substitute?", ["It increases", "It decreases",
  "Quantity demanded of tea falls", "Nothing"], "A",
  "People switch to the cheaper substitute, shifting tea's demand right.", {"B": "That happens with complements.",
  "C": "Tea's own price didn't change; its whole demand shifts.", "D": "Substitute prices shift demand."})
Q("mi_202", 2, "medium", "Demand is Qd = 100 − 2P and supply is Qs = 20 + 2P. What is the equilibrium price?", ["$20", "$40", "$30", "$60"], "A",
  "Set equal: 100 − 2P = 20 + 2P, so 80 = 4P and P = $20 (Q = 60).", {"B": "Solve 80 = 4P: P = 20.",
  "C": "Check: at $30, Qd = 40 and Qs = 80, a surplus.", "D": "60 is the equilibrium quantity."},
  check="solve(100-2*x-(20+2*x), x)[0]")
Q("mi_203", 2, "medium", "The government sets a price ceiling below equilibrium. What happens?", ["A shortage", "A surplus",
  "No effect", "The price rises to equilibrium"], "A",
  "At the low price, buyers want more than sellers offer.", {"B": "A surplus comes from a price floor above equilibrium.",
  "C": "A binding ceiling changes the market.", "D": "The ceiling legally stops the price from rising."})
Q("mi_204", 2, "medium", "Price rises 10% and quantity demanded falls 20%. What is the price elasticity of demand (absolute value)?", ["2", "0.5", "10", "200"], "A",
  "%ΔQ/%ΔP = 20/10 = 2, so demand is elastic.", {"B": "That's %ΔP/%ΔQ.", "C": "That's the difference.", "D": "That multiplies them."},
  check="20/10")
Q("mi_205", 2, "hard", "Demand is P = 10 − Q and the price is $4. What is consumer surplus?", ["$18", "$36", "$24", "$12"], "A",
  "At P = 4, Q = 6. Consumer surplus is the triangle: ½ × 6 × (10 − 4) = $18.",
  {"B": "Don't forget the ½ for a triangle.", "C": "That's total spending (4 × 6).", "D": "Use height 10 − 4 = 6."},
  check="Rational(1, 2)*6*(10-4)")
Q("mi_206", 2, "medium", "A tax is placed on a good whose demand is very inelastic. Who pays most of it?", ["Buyers", "Sellers",
  "They split it evenly", "The government"], "A",
  "The side that can't easily change its quantity bears more of the tax. Inelastic buyers keep buying at higher prices.",
  {"B": "Sellers bear more when supply is the less elastic side.", "C": "An even split needs equal elasticities.",
   "D": "The government collects it; buyers and sellers pay it."})

Q("mi_301", 3, "easy", "Total cost rises from $100 to $115 when output goes from 10 to 11 units. What is the marginal cost?", ["$15", "$10.45", "$115", "$11.50"], "A",
  "MC = ΔTC/ΔQ = 15/1 = $15.", {"B": "That's average total cost at 11 units.", "C": "That's total cost.", "D": "That's 115/10."},
  check="115-100")
Q("mi_302", 3, "medium", "A perfectly competitive firm maximizes profit where:", ["P = MC", "P = ATC", "MR > MC", "TR is largest"], "A",
  "For a price taker MR = P, and profit is maximized where MR = MC.", {"B": "That's the break-even point.",
  "C": "If MR > MC, producing more adds profit.", "D": "Revenue isn't profit."})
Q("mi_303", 3, "medium", "A firm's total cost is $300 for 20 units. What is its average total cost?", ["$15", "$6,000", "$0.067", "$280"], "A",
  "ATC = TC/Q = 300/20 = $15.", {"B": "Divide, don't multiply.", "C": "That's Q/TC.", "D": "Divide, don't subtract."}, check="300/20")
Q("mi_304", 3, "medium", "When should a firm shut down in the short run?", ["When price falls below average variable cost",
  "When price falls below average total cost", "When it earns zero economic profit", "When MC rises"], "A",
  "If P < AVC, it can't even cover its variable costs, so producing loses more than shutting down.",
  {"B": "Between AVC and ATC it loses money but should keep producing.", "C": "Zero economic profit is normal profit.",
   "D": "Rising MC is normal."})
Q("mi_305", 3, "hard", "In long-run equilibrium in perfect competition, what is true?", ["P = minimum ATC and economic profit is zero",
  "Firms earn positive economic profit", "P > MC", "Firms produce where ATC is rising steeply"], "A",
  "Entry and exit push price to the bottom of ATC, where profit is zero.", {"B": "Profit attracts entry until it's gone.",
  "C": "P = MC for a competitive firm.", "D": "They produce at the minimum of ATC."})

Q("mi_401", 4, "medium", "How does a monopoly pick its price and quantity?", ["Produce where MR = MC, then charge the price on the demand curve",
  "Set P = MC", "Set P = ATC", "Charge the highest price any buyer would pay"], "A",
  "MR = MC gives the quantity; demand shows the highest price that sells it.", {"B": "That's perfect competition.",
  "C": "That's break-even pricing.", "D": "Then it would sell only one unit (without price discrimination)."})
Q("mi_402", 4, "medium", "For a single-price monopoly with a downward-sloping demand curve, how does MR compare with price?", ["MR < P",
  "MR = P", "MR > P", "MR is always zero"], "A",
  "To sell one more unit it must lower the price on all units, so MR is below P.",
  {"B": "That's true for a price taker.", "C": "Lowering price can't add more than the price.", "D": "MR is zero only at one quantity."})
Q("mi_403", 4, "hard", "Firm A earns 50 by pricing high and 70 by pricing low if B prices high; 20 (high) and 30 (low) if B prices low. What is A's dominant strategy?",
  ["Price low", "Price high", "No dominant strategy", "Copy B"], "A",
  "Low beats high whatever B does: 70 > 50 and 30 > 20.", {"B": "High gives less in both cases.",
  "C": "Low is best in both cases, so it's dominant.", "D": "A dominant strategy doesn't depend on B."})
Q("mi_404", 4, "medium", "Under perfect price discrimination, what happens to consumer surplus?", ["It becomes zero", "It grows",
  "It stays the same as with one price", "It equals producer surplus"], "A",
  "Each buyer pays exactly their maximum, so the seller takes all the surplus.",
  {"B": "The seller captures it.", "C": "Charging each buyer their max removes it.", "D": "Producer surplus takes it all."})
Q("mi_405", 4, "hard", "What is true of a monopolistically competitive firm in long-run equilibrium?", ["Zero economic profit and excess capacity",
  "Positive economic profit", "P = MC", "It produces at minimum ATC"], "A",
  "Entry removes profit, but the downward-sloping demand means it stops short of minimum ATC.",
  {"B": "Entry wipes out profit.", "C": "P > MC because demand slopes down.", "D": "It produces less than the efficient scale."})

Q("mi_501", 5, "medium", "A worker's marginal product is 5 units and each unit sells for $4. What is her marginal revenue product?", ["$20", "$9", "$1.25", "$5"], "A",
  "MRP = MP × P = 5 × 4 = $20.", {"B": "Multiply, don't add.", "C": "That's 5/4.", "D": "That's MP."}, check="5*4")
Q("mi_502", 5, "medium", "In a competitive labor market, how many workers should a firm hire?", ["Until MRP equals the wage", "Until MP is largest",
  "As many as want jobs", "Until the wage is lowest"], "A",
  "Hire while a worker adds at least as much revenue as they cost.", {"B": "That ignores what the worker costs.",
  "C": "Firms hire for profit.", "D": "The wage is set by the market."})
Q("mi_503", 5, "medium", "What rule gives the least-cost mix of labor and capital?", ["MP_L/w = MP_K/r", "MP_L = MP_K", "w = r", "MP_L × w = MP_K × r"], "A",
  "Spend each dollar where it buys the most output, until the output per dollar is equal.", {"B": "That ignores input prices.",
  "C": "Input prices don't have to be equal.", "D": "Compare output per dollar: divide by the price."})
Q("mi_504", 5, "hard", "Compared with a competitive labor market, what does a monopsony employer do?", ["Hires fewer workers at a lower wage",
  "Hires more workers at a higher wage", "Hires the same number at a lower wage", "Pays exactly the MRP"], "A",
  "MRC is above the wage, so it stops hiring sooner and pays only what the supply curve requires.",
  {"B": "Market power cuts both.", "C": "It also hires fewer.", "D": "It pays less than the MRP."})
Q("mi_505", 5, "medium", "Why is the demand for bakers called a derived demand?", ["It comes from consumers' demand for bread",
  "It depends on bakers' wages only", "Bakers create their own demand", "It's set by the government"], "A",
  "Firms want workers because people want what the workers make.", {"B": "The wage moves along it; the demand comes from bread.",
  "C": "Demand for labor comes from the product market.", "D": "No; it comes from the product market."})

Q("mi_601", 6, "easy", "Which is a public good?", ["A lighthouse", "A slice of pizza", "A movie ticket", "A toll road at rush hour"], "A",
  "A lighthouse's light helps everyone (nonrival) and no ship can be excluded (nonexcludable).",
  {"B": "Rival and excludable: a private good.", "C": "Excludable: you need a ticket.", "D": "Excludable by tolls and rival when crowded."})
Q("mi_602", 6, "medium", "A factory's pollution harms nearby residents. Without intervention, what happens?", ["The good is overproduced",
  "The good is underproduced", "The market is efficient", "The price is too high"], "A",
  "The factory ignores the cost it puts on others, so it makes more than the socially best amount.",
  {"B": "That's for positive externalities.", "C": "An unpriced cost causes inefficiency.", "D": "The price is too low; it leaves out the external cost."})
Q("mi_603", 6, "medium", "Vaccines help people beyond those vaccinated. What policy moves the market toward the efficient amount?", ["A subsidy",
  "A tax", "A price ceiling", "A quota below current output"], "A",
  "A positive externality means too little is produced; a subsidy encourages more.",
  {"B": "A tax would reduce it further.", "C": "That could create a shortage.", "D": "That cuts output further."})
Q("mi_604", 6, "medium", "A country's Lorenz curve moves farther from the line of equality. What does that mean?", ["Income inequality increased",
  "Income inequality decreased", "Average income rose", "Poverty disappeared"], "A",
  "The farther the curve bows from the diagonal, the less equal the distribution (higher Gini).",
  {"B": "Moving closer to the line means more equal.", "C": "The curve shows shares, not levels.", "D": "It shows distribution, not poverty."})
Q("mi_605", 6, "hard", "A $2 per-unit tax cuts the quantity traded from 50 to 40. What is the deadweight loss?", ["$10", "$20", "$80", "$100"], "A",
  "DWL is the triangle: ½ × $2 × (50 − 40) = $10.", {"B": "Don't forget the ½.", "C": "That's the tax revenue, $2 × 40.",
  "D": "That's $2 × 50."},
  check="Rational(1, 2)*2*(50-40)")
