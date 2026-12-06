"""AP Statistics. Numeric answers re-solved in build.py (normcdf = standard normal CDF)."""
from _q import maker

SUBJECT = "ap_statistics"
UNITS = {1: "Exploring One-Variable Data", 2: "Exploring Two-Variable Data", 3: "Collecting Data",
         4: "Probability, Random Variables, and Probability Distributions", 5: "Sampling Distributions",
         6: "Inference for Categorical Data: Proportions", 7: "Inference for Quantitative Data: Means",
         8: "Inference for Categorical Data: Chi-Square", 9: "Inference for Quantitative Data: Slopes"}
QUESTIONS = []
Q = maker(QUESTIONS)

# Unit 1
Q("st_101", 1, "easy", "What is the mean of 2, 4, 4, 5, 10?", ["5", "4", "10", "25"], "A",
  "Add them (25) and divide by how many there are (5): 25/5 = 5.",
  {"B": "4 is the median (and the mode), not the mean.", "C": "10 is the largest value.", "D": "25 is the sum. Divide by 5."},
  check="(2+4+4+5+10)/5")
Q("st_102", 1, "medium", "A data set has one very large outlier. Which pair of statistics is resistant to it?",
  ["Median and IQR", "Mean and standard deviation", "Mean and IQR", "Median and range"], "A",
  "The median and IQR depend on the middle of the data, so one extreme value barely moves them.",
  {"B": "Both use every value's size, so one huge value pulls them a lot.", "C": "The mean is pulled toward the outlier.",
   "D": "The range is max − min, so the outlier changes it directly."})
Q("st_103", 1, "medium", "A test has mean 70 and standard deviation 8. What is the z-score of a score of 82?", ["1.5", "12", "−1.5", "0.67"], "A",
  "z = (82 − 70)/8 = 12/8 = 1.5. The score is 1.5 standard deviations above the mean.",
  {"B": "12 is how far above the mean it is in points. Divide by the SD.", "C": "82 is above the mean, so z is positive.",
   "D": "That's 8/12, upside down."},
  check="(82-70)/8")
Q("st_104", 1, "medium", "Q1 = 20 and Q3 = 30. Using the 1.5 × IQR rule, above what value is a point an outlier?", ["45", "35", "40", "60"], "A",
  "IQR = 10. Upper fence = Q3 + 1.5(IQR) = 30 + 15 = 45.",
  {"B": "Add 1.5 × IQR = 15, not 5.", "C": "That adds 1 × IQR. The rule uses 1.5.", "D": "Add to Q3, not to 2 × Q3."},
  check="30+1.5*(30-20)")
Q("st_105", 1, "hard", "In a normal distribution, what proportion of values are more than 1 standard deviation above the mean?",
  ["0.1587", "0.8413", "0.3413", "0.0228"], "A",
  "About 68% are within 1 SD, so 32% are outside, split evenly: about 16% above. Exactly, 1 − Φ(1) = 0.1587.",
  {"B": "That's the proportion below z = 1.", "C": "That's between the mean and z = 1.", "D": "That's above z = 2."},
  check="1-normcdf(1)")

# Unit 2
Q("st_201", 2, "easy", "Two variables have correlation r = −0.9. What does that mean?",
  ["A strong negative linear relationship", "A weak negative relationship", "One variable causes the other to drop",
   "90% of the points lie on the line"], "A",
  "|r| near 1 means strong and linear; the minus sign means as one goes up the other tends to go down.",
  {"B": "0.9 is close to 1, so it's strong.", "C": "Correlation alone never shows causation.",
   "D": "r isn't a percent of points. (r² = 0.81 is the share of variation explained.)"})
Q("st_202", 2, "medium", "The regression line is ŷ = 3 + 2x. What is the predicted y when x = 4?", ["11", "9", "20", "14"], "A",
  "ŷ = 3 + 2(4) = 11.", {"B": "That adds 3 + 2 + 4. Multiply 2 by 4 first.", "C": "That's (3 + 2) × 4.", "D": "That's 2(3 + 4). Only x is multiplied by 2."},
  check="3+2*4")
Q("st_203", 2, "medium", "With ŷ = 3 + 2x, a point at x = 4 has actual y = 14. What is its residual?", ["3", "−3", "11", "14"], "A",
  "Residual = actual − predicted = 14 − 11 = 3.",
  {"B": "Residual is actual minus predicted, not the reverse.", "C": "11 is the predicted value.", "D": "14 is the actual value."},
  check="14-(3+2*4)")
Q("st_204", 2, "medium", "A linear model has r² = 0.81. What does that mean?",
  ["81% of the variation in y is explained by the linear relationship with x", "The correlation is 0.81",
   "81% of predictions are correct", "The slope is 0.81"], "A",
  "r² is the fraction of the variation in the response that the linear model accounts for.",
  {"B": "r = ±0.9 here; r² is its square.", "C": "r² isn't a hit rate for predictions.", "D": "r² is unrelated to the slope's value."})
Q("st_205", 2, "hard", "r = 0.6, the SD of y is 10, and the SD of x is 4. What is the slope of the least-squares line?", ["1.5", "0.24", "15", "2.5"], "A",
  "b = r(s_y/s_x) = 0.6(10/4) = 1.5.", {"B": "That's r(s_x/s_y), flipped.", "C": "Multiply by r = 0.6 too.", "D": "That's s_y/s_x without r."},
  check="0.6*10/4")

# Unit 3
Q("st_301", 3, "easy", "What lets a study conclude that a treatment causes an effect?", ["Random assignment of treatments", "A large sample",
  "Random selection from the population", "Measuring many variables"], "A",
  "Random assignment balances other variables across groups, so the treatment is the main difference between them.",
  {"B": "A big observational study still can't rule out confounding.", "C": "Random selection lets you generalize, not show cause.",
   "D": "More measurements don't remove confounding."})
Q("st_302", 3, "medium", "A school splits students by grade, then randomly picks 20 from each grade. What kind of sample is this?",
  ["Stratified random sample", "Cluster sample", "Simple random sample", "Systematic sample"], "A",
  "Dividing into groups (strata) and sampling randomly within every group is stratified sampling.",
  {"B": "A cluster sample picks whole groups at random and takes everyone in them.",
   "C": "In an SRS every group of 80 is equally likely; here each grade is guaranteed 20.", "D": "Systematic picks every kth person from a list."})
Q("st_303", 3, "medium", "Why would an experiment block by age?", ["To reduce variability caused by age", "To remove the need for a control group",
  "To make the sample random", "To prevent the placebo effect"], "A",
  "Comparing treatments within similar-age groups removes age as a source of variation, so treatment effects are easier to see.",
  {"B": "Blocking doesn't replace a comparison group.", "C": "Blocking is about assignment, not how subjects are chosen.",
   "D": "Blinding and placebos handle that, not blocking."})
Q("st_304", 3, "medium", "A website asks visitors to vote in a poll. What is the biggest problem?", ["Voluntary response bias", "Undercoverage of website visitors",
  "Too small a sample", "Response bias from a leading question"], "A",
  "People with strong opinions choose to respond, so the results overstate strong views.",
  {"B": "The problem is who chooses to answer, not who can see it.", "C": "Even a huge voluntary sample stays biased.",
   "D": "Nothing says the question is worded badly."})
Q("st_305", 3, "hard", "A study finds kids who eat breakfast get better grades. Family income could explain both. What is income here?",
  ["A confounding variable", "The response variable", "The explanatory variable", "A placebo"], "A",
  "Income is linked to both breakfast and grades, so its effect can't be separated from breakfast's.",
  {"B": "Grades are the response.", "C": "Breakfast is the explanatory variable.", "D": "A placebo is a fake treatment."})

# Unit 4
Q("st_401", 4, "easy", "A and B are independent with P(A) = 0.3 and P(B) = 0.5. What is P(A and B)?", ["0.15", "0.8", "0.2", "0.65"], "A",
  "For independent events, multiply: 0.3 × 0.5 = 0.15.", {"B": "That adds them, which is for 'or' (and only if disjoint).",
  "C": "That subtracts them.", "D": "That's P(A or B) = 0.3 + 0.5 − 0.15."},
  check="0.3*0.5")
Q("st_402", 4, "medium", "P(A) = 0.3, P(B) = 0.5, and P(A and B) = 0.1. What is P(A or B)?", ["0.7", "0.8", "0.9", "0.15"], "A",
  "P(A or B) = P(A) + P(B) − P(A and B) = 0.8 − 0.1 = 0.7.",
  {"B": "Subtract the overlap so it isn't counted twice.", "C": "Subtract the overlap, don't add it.", "D": "That's P(A)·P(B)."},
  check="0.3+0.5-0.1")
Q("st_403", 4, "medium", "A fair coin is flipped 5 times. What is the probability of exactly 2 heads?", ["0.3125", "0.4", "0.0625", "0.5"], "A",
  "Binomial: C(5,2)(0.5)²(0.5)³ = 10/32 = 0.3125.",
  {"B": "That's 2/5. Use the binomial formula.", "C": "That's 1/16, missing the 10 ways to choose which flips are heads.",
   "D": "Exactly 2 is one of 6 possible counts; it's not a coin flip."},
  check="binomial(5, 2)*Rational(1, 2)**5")
Q("st_404", 4, "medium", "A game pays $10 with probability 0.3 and $0 otherwise. What is the expected payout?", ["$3", "$5", "$7", "$10"], "A",
  "E(X) = 10(0.3) + 0(0.7) = $3.", {"B": "That averages $0 and $10 as if equally likely.", "C": "That uses 0.7 for the $10 outcome.",
  "D": "$10 is the most you can win."},
  check="10*0.3")
Q("st_405", 4, "hard", "P(A and B) = 0.12 and P(B) = 0.4. What is P(A | B)?", ["0.3", "0.048", "0.12", "0.52"], "A",
  "P(A | B) = P(A and B)/P(B) = 0.12/0.4 = 0.3.", {"B": "Divide, don't multiply.", "C": "That's P(A and B).", "D": "That adds them."},
  check="0.12/0.4")
Q("st_406", 4, "hard", "Each free throw goes in with probability 0.2, independently. What is the chance the first make is on the 3rd shot?",
  ["0.128", "0.2", "0.008", "0.488"], "A",
  "Miss, miss, make: 0.8 × 0.8 × 0.2 = 0.128.", {"B": "That's the chance of a make on any one shot.",
  "C": "That's 0.2³, three makes in a row.", "D": "That's the chance of at least one make in 3 shots."},
  check="0.8**2*0.2")

# Unit 5
Q("st_501", 5, "easy", "A population has σ = 12. What is the standard deviation of the sample mean for samples of size 36?", ["2", "12", "0.33", "72"], "A",
  "σ/√n = 12/6 = 2.", {"B": "Averages vary less than single values; divide by √n.", "C": "That's 12/36; use √36 = 6.",
  "D": "Divide by √n, don't multiply."},
  check="12/sqrt(36)")
Q("st_502", 5, "medium", "The population is skewed right. What does the Central Limit Theorem say about sample means from large samples?",
  ["Their distribution is approximately normal", "They are skewed right like the population", "They all equal the population mean",
   "Their spread grows with sample size"], "A",
  "With a large enough sample size, the sampling distribution of x̄ is approximately normal, whatever the population's shape.",
  {"B": "The skew fades as n grows.", "C": "They center on μ but still vary.", "D": "The spread shrinks: σ/√n."})
Q("st_503", 5, "medium", "The true proportion is p = 0.4. What is the standard deviation of p̂ for samples of 100?", ["0.049", "0.24", "0.0024", "0.4"], "A",
  "√(p(1 − p)/n) = √(0.24/100) ≈ 0.049.", {"B": "That's p(1 − p). Divide by n and take the square root.",
  "C": "Take the square root of 0.0024.", "D": "That's p itself."},
  check="sqrt(0.4*0.6/100)")
Q("st_504", 5, "hard", "μ = 50, σ = 10. For random samples of 25, what is P(x̄ > 52)?", ["0.1587", "0.4207", "0.0228", "0.8413"], "A",
  "SE = 10/√25 = 2. z = (52 − 50)/2 = 1. P(z > 1) = 0.1587.",
  {"B": "That uses σ = 10 instead of the SE of 2 (z = 0.2).", "C": "That's P(z > 2).", "D": "That's P(x̄ < 52)."},
  check="1-normcdf(1)")
Q("st_505", 5, "medium", "Why is the sample mean called an unbiased estimator of μ?", ["Its sampling distribution is centered at μ",
  "Every sample mean equals μ", "It has the smallest possible variability", "It uses random samples"], "A",
  "Unbiased means that on average, over many samples, the statistic hits the parameter.",
  {"B": "Individual sample means vary.", "C": "That's about precision, not bias.", "D": "Random sampling helps, but unbiased is about the center."})

# Unit 6
Q("st_601", 6, "easy", "What does '95% confident' mean for a confidence interval?",
  ["95% of intervals made this way capture the true proportion", "There's a 95% chance the sample proportion is in the interval",
   "95% of the population is in the interval", "The true proportion changes 5% of the time"], "A",
  "The 95% describes the method: in the long run, 95% of such intervals contain the parameter.",
  {"B": "The sample proportion is always at the center of its own interval.", "C": "The interval is about a parameter, not individuals.",
   "D": "The true proportion is fixed."})
Q("st_602", 6, "medium", "p̂ = 0.5 from n = 100. What is the margin of error for a 95% interval (z* = 1.96)?", ["0.098", "0.05", "0.196", "0.0098"], "A",
  "SE = √(0.25/100) = 0.05. ME = 1.96 × 0.05 = 0.098.", {"B": "That's the SE. Multiply by z*.", "C": "That uses SE = 0.1.",
  "D": "Check the SE: √0.0025 = 0.05."},
  check="1.96*sqrt(0.5*0.5/100)")
Q("st_603", 6, "medium", "How does quadrupling the sample size change the margin of error?", ["It halves it", "It quarters it", "It doubles it", "No change"], "A",
  "ME has √n in the denominator: √4 = 2, so it's cut in half.", {"B": "ME depends on √n, not n.", "C": "More data shrinks the margin.",
  "D": "n appears in the formula."})
Q("st_604", 6, "medium", "Testing H₀: p = 0.5 with p̂ = 0.56 from n = 100. What is the z test statistic?", ["1.2", "0.06", "0.6", "2.4"], "A",
  "z = (0.56 − 0.5)/√(0.5·0.5/100) = 0.06/0.05 = 1.2.", {"B": "That's the difference. Divide by the SE.",
  "C": "SE = 0.05, not 0.1.", "D": "SE = √(0.25/100) = 0.05, not 0.025."},
  check="(0.56-0.5)/sqrt(0.5*0.5/100)")
Q("st_605", 6, "hard", "What is a Type I error?", ["Rejecting H₀ when H₀ is true", "Failing to reject H₀ when it's false",
  "Rejecting H₀ when it's false", "Using the wrong test"], "A",
  "Type I = a false alarm: concluding there's an effect when there isn't. Its probability is α.",
  {"B": "That's a Type II error.", "C": "That's a correct decision.", "D": "Error types are about decisions, not choice of test."})

# Unit 7
Q("st_701", 7, "easy", "When do you use t instead of z for inference about a mean?", ["When σ is unknown and s is used", "When n is larger than 30",
  "When the data are categorical", "When the sample is random"], "A",
  "Estimating σ with s adds uncertainty; the t distribution accounts for it.",
  {"B": "Large n alone isn't the reason; it's using s.", "C": "Categorical data use proportions (z).", "D": "Both need random samples."})
Q("st_702", 7, "medium", "A one-sample t interval uses n = 15. How many degrees of freedom?", ["14", "15", "16", "13"], "A",
  "df = n − 1 = 14.", {"B": "Subtract 1.", "C": "Subtract 1, don't add.", "D": "Only subtract 1."}, check="15-1")
Q("st_703", 7, "medium", "x̄ = 52, s = 6, n = 36. Testing H₀: μ = 50, what is t?", ["2", "0.33", "12", "1"], "A",
  "t = (52 − 50)/(6/√36) = 2/1 = 2.", {"B": "That divides by s, not s/√n.", "C": "That multiplies by √n twice.",
  "D": "SE = 6/6 = 1, and the difference is 2."},
  check="(52-50)/(6/sqrt(36))")
Q("st_704", 7, "medium", "The same students take a test before and after tutoring. Which procedure fits?", ["Paired t on the differences",
  "Two-sample t", "Chi-square test", "One-proportion z"], "A",
  "Each student has two linked scores; analyze their differences.", {"B": "The groups aren't independent; they're the same students.",
  "C": "Scores are quantitative.", "D": "Scores aren't a proportion."})
Q("st_705", 7, "hard", "A test gives p = 0.03 with α = 0.05. What's the right conclusion?", ["Reject H₀; there's convincing evidence for Hₐ",
  "Accept H₀", "There's a 3% chance H₀ is true", "Fail to reject H₀"], "A",
  "p < α, so the result is statistically significant: reject H₀.", {"B": "We never 'accept' H₀, and here we reject it.",
  "C": "The p-value assumes H₀ is true; it isn't the probability H₀ is true.", "D": "0.03 < 0.05, so we do reject."})

# Unit 8
Q("st_801", 8, "easy", "200 people choose among 4 flavors. H₀: all flavors equally popular. What is each expected count?", ["50", "200", "4", "25"], "A",
  "200/4 = 50.", {"B": "That's the total.", "C": "That's the number of categories.", "D": "Divide by 4, not 8."}, check="200/4")
Q("st_802", 8, "medium", "One cell has observed 60 and expected 50. What does it add to χ²?", ["2", "10", "0.2", "100"], "A",
  "(O − E)²/E = 100/50 = 2.", {"B": "Square the difference and divide by E.", "C": "Divide by E = 50: 100/50.",
  "D": "Divide (O − E)² by E."},
  check="(60-50)**2/50")
Q("st_803", 8, "medium", "A two-way table has 3 rows and 4 columns. What are the degrees of freedom?", ["6", "12", "7", "5"], "A",
  "(r − 1)(c − 1) = 2 × 3 = 6.", {"B": "That's the number of cells.", "C": "Multiply (3 − 1)(4 − 1), don't add.",
  "D": "(r − 1)(c − 1) = 6."},
  check="(3-1)*(4-1)")
Q("st_804", 8, "medium", "One random sample records each person's age group and favorite sport. Which test checks if they're related?",
  ["Chi-square test of independence", "Chi-square test of homogeneity", "Goodness of fit", "Two-sample t"], "A",
  "One sample, two categorical variables: independence.", {"B": "Homogeneity compares separate samples on one variable.",
  "C": "Goodness of fit has one variable.", "D": "Both variables are categorical."})
Q("st_805", 8, "hard", "Which condition must hold for a chi-square test?", ["All expected counts are at least 5", "All observed counts are at least 10",
  "The data are normal", "n is at least 30"], "A",
  "The chi-square approximation needs large expected counts (all ≥ 5).",
  {"B": "The condition is on expected counts.", "C": "Chi-square uses counts, not normal data.", "D": "That's a rule of thumb for means."})

# Unit 9
Q("st_901", 9, "medium", "What is the null hypothesis in a t test for the slope of a regression line?", ["β = 0", "b = 0", "r = 1", "β = b"], "A",
  "H₀ says there's no linear relationship in the population: the true slope β is 0.",
  {"B": "Hypotheses are about the parameter β, not the sample slope b.", "C": "That's a perfect relationship.",
   "D": "b is a sample statistic."})
Q("st_902", 9, "medium", "A slope test uses n = 20 points. How many degrees of freedom?", ["18", "19", "20", "17"], "A",
  "df = n − 2 for regression (two estimated parameters).", {"B": "Regression uses n − 2.", "C": "Subtract 2.", "D": "Only subtract 2."},
  check="20-2")
Q("st_903", 9, "medium", "Sample slope b = 1.2 with SE = 0.4. What is t for H₀: β = 0?", ["3", "0.48", "1.6", "0.33"], "A",
  "t = b/SE = 1.2/0.4 = 3.", {"B": "Divide, don't multiply.", "C": "That adds them.", "D": "That's SE/b."},
  check="1.2/0.4")
Q("st_904", 9, "hard", "b = 1.2, SE = 0.4, and t* = 2.1. What is the confidence interval for the slope?", ["(0.36, 2.04)", "(0.8, 1.6)",
  "(−0.9, 3.3)", "(1.16, 1.24)"], "A",
  "1.2 ± 2.1(0.4) = 1.2 ± 0.84.", {"B": "That's ±1 SE. Multiply the SE by t*.", "C": "That uses ±t* without the SE.",
  "D": "Multiply t* by SE = 0.4."})
Q("st_905", 9, "hard", "A residual plot shows a clear U-shaped curve. What does that mean?", ["A linear model isn't appropriate",
  "The correlation is strong", "The residuals are normal", "There are no outliers"], "A",
  "A pattern in the residuals means the line misses a curved relationship.",
  {"B": "Curvature is about form, not strength.", "C": "A residual plot shows fit, not normality.", "D": "It says nothing about outliers."})
