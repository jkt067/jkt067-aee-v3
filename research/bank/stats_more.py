"""AP Statistics, questions 6–8 per unit."""
from _q import maker

SUBJECT = "ap_statistics"
QUESTIONS = []
Q = maker(QUESTIONS)

Q("st_106", 1, "medium", "A histogram of incomes has a long tail to the right. How do the mean and median compare?", ["The mean is greater than the median",
  "The median is greater than the mean", "They are equal", "You can't tell from the shape"], "A",
  "The few very large values pull the mean toward the tail; the median stays put.",
  {"B": "That happens with a tail to the left.", "C": "They're equal only for symmetric shapes.", "D": "Skew tells you which way the mean is pulled."})
Q("st_107", 1, "medium", "Every value in a data set is increased by 5. What happens to the mean and standard deviation?", ["Mean rises by 5; SD stays the same",
  "Both rise by 5", "Mean stays the same; SD rises by 5", "Both stay the same"], "A",
  "Adding a constant shifts the center but doesn't change how spread out the values are.",
  {"B": "Spread doesn't change when everything shifts together.", "C": "The center moves with the data.", "D": "The center moves up by 5."})
Q("st_108", 1, "hard", "In a normal distribution, what proportion of values are below z = −1?", ["0.1587", "0.8413", "0.3413", "0.5"], "A",
  "By symmetry it's the same as the area above z = 1: 0.1587.",
  {"B": "That's the area below z = +1.", "C": "That's between −1 and the mean.", "D": "That's the area below the mean, z = 0."},
  check="normcdf(-1)")

Q("st_206", 2, "medium", "One point lies far to the right of the others in x and off the line's pattern. What is it?", ["A high-leverage point that may be influential",
  "A point with a small residual", "A point that can't affect the slope", "Proof the relationship is nonlinear"], "A",
  "Points with extreme x-values can pull the regression line toward them.",
  {"B": "Off the pattern means a large residual or a big pull on the line.", "C": "Extreme x-values can change the slope a lot.",
   "D": "One unusual point doesn't show the overall form."})
Q("st_207", 2, "medium", "Heights are changed from inches to centimeters. What happens to the correlation with weight?", ["It stays the same",
  "It is multiplied by 2.54", "It becomes 1", "It is divided by 2.54"], "A",
  "Correlation has no units, so changing units doesn't change r.",
  {"B": "r doesn't depend on units.", "C": "Changing units doesn't make the fit perfect.", "D": "r doesn't depend on units."})
Q("st_208", 2, "hard", "A scatterplot shows y growing faster and faster (exponential). Which transformation makes it linear?", ["Plot ln(y) against x",
  "Plot y against x²", "Plot y² against x", "Plot 1/x against y"], "A",
  "If y = abˣ, then ln(y) = ln(a) + x·ln(b), which is linear in x.",
  {"B": "That straightens a quadratic, not an exponential.", "C": "Squaring y curves it more.", "D": "That fits an inverse pattern."})

Q("st_306", 3, "medium", "In a double-blind experiment, who doesn't know which treatment each subject gets?", ["The subjects and the people measuring the results",
  "Only the subjects", "Only the researchers", "The statistician"], "A",
  "Both groups are kept unaware so expectations can't bias the results.",
  {"B": "That's single-blind.", "C": "That's also single-blind.", "D": "Blinding is about subjects and evaluators."})
Q("st_307", 3, "easy", "A survey calls only landline phones. What is the main problem?", ["Undercoverage: people without landlines are left out",
  "Voluntary response bias", "Nonresponse bias only", "The sample is too large"], "A",
  "Part of the population has no chance of being chosen.",
  {"B": "People aren't choosing to join; the method leaves some out.", "C": "Nonresponse is about people chosen who don't answer.",
   "D": "Size doesn't fix who's missing."})
Q("st_308", 3, "hard", "Why do experiments randomly assign subjects to treatments?", ["To create groups that are similar except for the treatment",
  "To make the results apply to everyone", "To get a bigger sample", "To avoid needing a control group"], "A",
  "Randomization balances other variables across groups on average.",
  {"B": "That comes from random selection, not assignment.", "C": "Assignment doesn't change sample size.",
   "D": "Comparison groups are still needed."})

Q("st_407", 4, "medium", "A fair die is rolled 4 times. What is P(at least one 6)?", ["0.5177", "0.6667", "0.4823", "0.1667"], "A",
  "1 − P(no 6s) = 1 − (5/6)⁴ = 0.5177.",
  {"B": "That adds 4 × 1/6, which double-counts overlaps.", "C": "That's P(no 6s).", "D": "That's one roll."},
  check="1-Rational(5, 6)**4")
Q("st_408", 4, "hard", "X and Y are independent with SDs 3 and 4. What is the SD of X + Y?", ["5", "7", "1", "25"], "A",
  "Variances add: 9 + 16 = 25, so SD = 5.",
  {"B": "SDs don't add; variances do.", "C": "That subtracts the SDs.", "D": "That's the variance. Take the square root."},
  check="sqrt(3**2+4**2)")

Q("st_506", 5, "medium", "How does increasing the sample size change the sampling distribution of p̂?", ["It becomes less spread out",
  "It becomes more spread out", "Its center moves toward 0.5", "It becomes skewed"], "A",
  "SD = √(p(1 − p)/n) shrinks as n grows.",
  {"B": "Larger samples vary less.", "C": "Its center stays at p.", "D": "It becomes more normal, not skewed."})
Q("st_507", 5, "medium", "n = 50 and p = 0.1. Can you use a normal approximation for p̂?", ["No, because np = 5 is less than 10",
  "Yes, because n is at least 30", "Yes, because p is small", "No, because n is too large"], "A",
  "The check is np ≥ 10 and n(1 − p) ≥ 10. Here np = 5.",
  {"B": "The n ≥ 30 rule is for means, not proportions.", "C": "A small p makes the shape skewed.", "D": "Large n helps."})
Q("st_508", 5, "hard", "What is the mean of the sampling distribution of p̂?", ["p, the population proportion", "0.5",
  "p̂ from the first sample", "n·p"], "A",
  "p̂ is an unbiased estimator: its sampling distribution centers at p.",
  {"B": "It centers on the true p.", "C": "One sample's p̂ varies.", "D": "That's the mean count, not the proportion."})

Q("st_606", 6, "medium", "Going from 95% to 90% confidence (same data) does what to the interval?", ["Makes it narrower", "Makes it wider",
  "Leaves it the same", "Moves its center"], "A",
  "Lower confidence uses a smaller z*, so the margin of error shrinks.",
  {"B": "Wider intervals come with higher confidence.", "C": "z* changes, so the width changes.", "D": "The center is still p̂."})
Q("st_607", 6, "medium", "How large a sample gives a margin of error of 0.03 at 95% confidence (use p = 0.5, z* = 1.96)?", ["1068", "4269", "33", "534"], "A",
  "n = (1.96/0.03)² × 0.25 = 1067.1, so round up to 1068.",
  {"B": "That leaves out p(1 − p) = 0.25.", "C": "That forgets to square 1.96/0.03.", "D": "That's half the needed size."},
  check="ceiling((1.96/0.03)**2*0.25)")
Q("st_608", 6, "hard", "Which change increases the power of a significance test?", ["A larger sample size", "A smaller α",
  "A smaller sample size", "A true value closer to the null"], "A",
  "More data makes real differences easier to detect.",
  {"B": "A smaller α makes rejecting harder, lowering power.", "C": "Less data lowers power.",
   "D": "Smaller differences are harder to detect."})

Q("st_706", 7, "medium", "Comparing mean test scores of two separate classes calls for:", ["A two-sample t procedure", "A paired t procedure",
  "A chi-square test", "A one-proportion z test"], "A",
  "Two independent groups, quantitative data.",
  {"B": "Paired is for linked measurements on the same subjects.", "C": "Chi-square is for categorical counts.",
   "D": "Scores are quantitative, not proportions."})
Q("st_707", 7, "medium", "For the same confidence level, how does t* (with few degrees of freedom) compare with z*?", ["t* is larger",
  "t* is smaller", "They are equal", "It depends on the mean"], "A",
  "The t distribution has heavier tails, so you go farther out to capture the same area.",
  {"B": "Heavier tails push t* out.", "C": "They're equal only as df grows very large.", "D": "Critical values don't depend on the mean."})
Q("st_708", 7, "hard", "A sample of 40 is slightly skewed with no outliers. Is a t interval for the mean reasonable?", ["Yes, because n is large enough for the CLT",
  "No, because the data must be normal", "No, because n must be over 100", "Yes, but only with a z interval"], "A",
  "With n ≥ 30 and no strong skew or outliers, t procedures work well.",
  {"B": "The sampling distribution of x̄ is close to normal here.", "C": "30 is usually enough.", "D": "σ is unknown, so use t."})

Q("st_806", 8, "medium", "A chi-square test gives a very large χ² statistic. What does that suggest?", ["Observed counts differ a lot from expected; evidence against H₀",
  "The data fit H₀ well", "The sample is too small", "The test was done wrong"], "A",
  "Large χ² means big gaps between observed and expected counts.",
  {"B": "Good fit gives a small χ².", "C": "χ² size isn't about sample size alone.", "D": "Large values are possible results."})
Q("st_807", 8, "medium", "A two-way table has 200 people. A cell's row total is 60 and its column total is 50. What is its expected count?", ["15", "30", "110", "12"], "A",
  "(row total × column total)/grand total = 60 × 50/200 = 15.",
  {"B": "Divide by the grand total, 200.", "C": "That adds the totals.", "D": "Recompute: 3000/200 = 15."},
  check="60*50/200")
Q("st_808", 8, "hard", "A goodness-of-fit test has 5 categories. How many degrees of freedom?", ["4", "5", "6", "10"], "A",
  "df = number of categories − 1 = 4.",
  {"B": "Subtract 1 from the number of categories.", "C": "Subtract 1, don't add.", "D": "That's not the formula; use k − 1."},
  check="5-1")

Q("st_906", 9, "medium", "In regression output, what does s (the residual standard deviation) tell you?", ["The typical distance of points from the regression line",
  "The slope of the line", "The correlation", "The standard error of the slope"], "A",
  "s measures the typical size of a residual.",
  {"B": "The slope is b.", "C": "Correlation is r.", "D": "That's SE_b, a different value."})
Q("st_907", 9, "medium", "Which is NOT a condition for inference about a regression slope?", ["The x-values are normally distributed",
  "The relationship is linear", "Residuals have roughly equal spread", "Residuals are roughly normal"], "A",
  "Conditions are about the residuals and the form, not the distribution of x.",
  {"B": "Linearity is required.", "C": "Equal spread is required.", "D": "Normal residuals are required."})
Q("st_908", 9, "hard", "Computer output shows a slope of 2.5 with SE 0.5. What is the t statistic for H₀: β = 0?", ["5", "1.25", "0.2", "3"], "A",
  "t = 2.5/0.5 = 5.", {"B": "That multiplies; divide instead.", "C": "That's SE/b, upside down.", "D": "That adds 2.5 + 0.5."},
  check="2.5/0.5")
