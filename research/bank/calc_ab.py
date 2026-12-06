"""AP Calculus AB questions. `check` is solved by sympy in build.py, independently of the key."""
SUBJECT = "ap_calculus_ab"
UNITS = {7: "Differential Equations"}
QUESTIONS = []


def Q(id, unit, difficulty, prompt, choices, answer, explanation, why_wrong, check=None, antideriv=False):
    QUESTIONS.append(dict(id=id, unit=unit, difficulty=difficulty, prompt=prompt, choices=choices, answer=answer,
                          explanation=explanation, why_wrong=why_wrong, check=check, antideriv=antideriv))


# ---------- Unit 1: Limits and Continuity ----------
Q("ab_101", 1, "easy", "What is lim(x→2) (x² + 3x)?", ["10", "4", "6", "Does not exist"], "A",
  "Polynomials are continuous, so plug in: 2² + 3·2 = 4 + 6 = 10.",
  {"B": "That's only the x² part. Add 3x = 6 too.", "C": "That's only the 3x part. Add x² = 4 too.",
   "D": "Polynomials are continuous everywhere, so the limit is just the value at x = 2."},
  check="limit(x**2+3*x, x, 2)")
Q("ab_102", 1, "medium", "What is lim(x→0) sin(5x)/x?", ["5", "1", "0", "1/5"], "A",
  "Rewrite as 5·sin(5x)/(5x). As x → 0, sin(5x)/(5x) → 1, so the limit is 5·1 = 5.",
  {"B": "lim sin(u)/u = 1 needs the same thing inside and below. Here it's 5x over x, so multiply and divide by 5.",
   "C": "Plugging in gives 0/0, which is indeterminate, not 0.",
   "D": "The 5 ends up multiplying, not dividing: sin(5x)/x = 5·sin(5x)/(5x)."},
  check="limit(sin(5*x)/x, x, 0)")
Q("ab_103", 1, "medium", "What is lim(x→∞) (3x² − x)/(6x² + 4)?", ["1/2", "3", "0", "The limit is infinite"], "A",
  "Same degree on top and bottom, so the limit is the ratio of leading coefficients: 3/6 = 1/2.",
  {"B": "Divide the leading coefficients: 3/6, not 3 alone.",
   "C": "The limit is 0 only when the bottom has the higher degree. Here both are degree 2.",
   "D": "The limit is infinite only when the top has the higher degree."},
  check="limit((3*x**2-x)/(6*x**2+4), x, oo)")
Q("ab_104", 1, "medium", "What is lim(x→4) (√x − 2)/(x − 4)?", ["1/4", "1/2", "0", "4"], "A",
  "Factor x − 4 = (√x − 2)(√x + 2). Cancel to get 1/(√x + 2), then plug in: 1/(2 + 2) = 1/4.",
  {"B": "After canceling you get 1/(√x + 2). At x = 4 that's 1/(2 + 2), not 1/2.",
   "C": "Plugging in gives 0/0, an indeterminate form. Simplify first.",
   "D": "Check the cancellation: the leftover factor is in the denominator, giving 1/(√x + 2)."},
  check="limit((sqrt(x)-2)/(x-4), x, 4)")
Q("ab_105", 1, "hard",
  "f(x) = x² + k for x < 1, and f(x) = 3x − 1 for x ≥ 1. For what value of k is f continuous at x = 1?",
  ["1", "2", "3", "−1"], "A",
  "Both pieces must meet at x = 1. Left: 1² + k = 1 + k. Right: 3(1) − 1 = 2. So 1 + k = 2 and k = 1.",
  {"B": "2 is the value of the right piece at x = 1. k is what you add to 1² to reach it.",
   "C": "Set 1 + k equal to 3(1) − 1 = 2, not to 3 + 1.",
   "D": "Solve 1 + k = 2: k = 1, not −1."},
  check="solve(1+k-2, k)[0]")
Q("ab_106", 1, "easy",
  "f is continuous on [1, 4], f(1) = −2, and f(4) = 5. Which must be true?",
  ["f(c) = 0 for some c between 1 and 4", "f(c) = 6 for some c between 1 and 4",
   "f is increasing on [1, 4]", "f′(c) = 7/3 for some c between 1 and 4"], "A",
  "The Intermediate Value Theorem: a continuous function hits every value between f(1) = −2 and f(4) = 5, and 0 is between them.",
  {"B": "6 is outside the range −2 to 5, so the IVT says nothing about it.",
   "C": "f could go up and down; continuity alone doesn't make it increasing.",
   "D": "That's the Mean Value Theorem, which also needs f to be differentiable. We only know it's continuous."})
Q("ab_107", 1, "hard", "What is lim(x→0) (1 − cos x)/x²?", ["1/2", "0", "1", "2"], "A",
  "Multiply by (1 + cos x)/(1 + cos x): (1 − cos²x)/(x²(1 + cos x)) = (sin x/x)²·1/(1 + cos x) → 1·1/2 = 1/2.",
  {"B": "lim (1 − cos x)/x = 0, but here the bottom is x², which goes to 0 faster.",
   "C": "(sin x/x)² → 1, but there's still the factor 1/(1 + cos x) → 1/2.",
   "D": "The 2 from 1 + cos x is in the denominator, giving 1/2."},
  check="limit((1-cos(x))/x**2, x, 0)")

# ---------- Unit 2: Differentiation: Definition and Fundamental Properties ----------
Q("ab_201", 2, "easy", "What is lim(h→0) [(3 + h)² − 9]/h?", ["6", "9", "3", "0"], "A",
  "This is the definition of the derivative of x² at x = 3. The derivative is 2x, so 2·3 = 6. (Or expand: (6h + h²)/h = 6 + h → 6.)",
  {"B": "9 is f(3) = 3², the value, not the slope.",
   "C": "Expanding (3 + h)² gives 9 + 6h + h², so the limit is 6, not 3.",
   "D": "Plugging in h = 0 gives 0/0, which is indeterminate. Simplify first."},
  check="limit(((3+x)**2-9)/x, x, 0)")
Q("ab_202", 2, "easy", "If f(x) = 4√x, what is f′(x)?", ["2/√x", "4/√x", "1/(2√x)", "2√x"], "A",
  "4√x = 4x^(1/2). Power rule: 4·(1/2)x^(−1/2) = 2/√x.",
  {"B": "Bring down the 1/2: 4·(1/2) = 2, not 4.",
   "C": "That's the derivative of √x alone. Multiply by 4.",
   "D": "Lower the exponent by one: x^(1/2) becomes x^(−1/2), which puts √x in the denominator."},
  check="diff(4*sqrt(x), x)")
Q("ab_203", 2, "medium", "What is the slope of the tangent line to f(x) = x³ − 2x at x = 2?",
  ["10", "4", "12", "8"], "A",
  "f′(x) = 3x² − 2, so f′(2) = 12 − 2 = 10.",
  {"B": "4 is f(2) = 8 − 4, the height of the curve, not its slope.",
   "C": "12 is just 3x² at x = 2. The −2x term contributes −2.",
   "D": "The derivative of −2x is −2, not −4."},
  check="diff(x**3-2*x, x).subs(x, 2)")
Q("ab_204", 2, "medium", "What is the equation of the tangent line to y = x² + 1 at x = 1?",
  ["y = 2x", "y = 2x + 2", "y = x + 1", "y = 2x − 1"], "A",
  "Point: (1, 2). Slope: y′ = 2x = 2. Line: y − 2 = 2(x − 1), so y = 2x.",
  {"B": "This has the right slope but doesn't pass through (1, 2): at x = 1 it gives 4.",
   "C": "The slope at x = 1 is 2, not 1.",
   "D": "At x = 1 this gives 1, but the curve is at y = 2."})
Q("ab_205", 2, "medium", "If f(x) = x²eˣ, what is f′(x)?", ["eˣ(x² + 2x)", "2xeˣ", "x²eˣ", "eˣ(x² + 2)"], "A",
  "Product rule: (x²)′eˣ + x²(eˣ)′ = 2xeˣ + x²eˣ = eˣ(x² + 2x).",
  {"B": "That multiplies the two derivatives. The product rule is f′g + fg′.",
   "C": "That's only the fg′ term. Add f′g = 2xeˣ.",
   "D": "The derivative of x² is 2x, not 2."},
  check="diff(x**2*exp(x), x)")
Q("ab_206", 2, "medium", "What is d/dx [x/(x + 1)]?", ["1/(x + 1)²", "−1/(x + 1)²", "1", "(2x + 1)/(x + 1)²"], "A",
  "Quotient rule: [(1)(x + 1) − x(1)]/(x + 1)² = 1/(x + 1)².",
  {"B": "The order is (low·d-high − high·d-low): (x + 1) − x = +1, not −1.",
   "C": "You can't divide the derivatives: 1/1 is not the quotient rule.",
   "D": "That adds the two terms. The quotient rule subtracts: (x + 1) − x."},
  check="diff(x/(x+1), x)")
Q("ab_207", 2, "medium", "Let f(x) = |x − 2|. Which is true at x = 2?",
  ["f is continuous but not differentiable", "f is differentiable but not continuous",
   "f is both continuous and differentiable", "f is neither continuous nor differentiable"], "A",
  "The graph is a V with its corner at x = 2. No break, so it's continuous. The slope jumps from −1 to 1, so there's no derivative there.",
  {"B": "Differentiable always implies continuous, so this combination is impossible.",
   "C": "The left slope is −1 and the right slope is 1. They don't match, so no derivative at the corner.",
   "D": "There's no gap or jump in the graph, so it is continuous."})
Q("ab_208", 2, "hard", "What is lim(h→0) [sin(π/3 + h) − sin(π/3)]/h?", ["1/2", "√3/2", "0", "Does not exist"], "A",
  "This is the derivative of sin x at x = π/3. The derivative is cos x, and cos(π/3) = 1/2.",
  {"B": "√3/2 is sin(π/3), the value. The limit asks for the slope, cos(π/3).",
   "C": "0/0 is indeterminate. This form is the definition of a derivative.",
   "D": "sin x is differentiable everywhere, so this limit exists."},
  check="limit((sin(pi/3+x)-sin(pi/3))/x, x, 0)")

# ---------- Unit 3: Differentiation: Composite, Implicit, and Inverse Functions ----------
Q("ab_301", 3, "easy", "What is d/dx (2x + 1)⁵?", ["10(2x + 1)⁴", "5(2x + 1)⁴", "2(2x + 1)⁴", "10(2x + 1)⁵"], "A",
  "Chain rule: 5(2x + 1)⁴ times the inside's derivative, 2. That's 10(2x + 1)⁴.",
  {"B": "Missing the chain rule: multiply by the derivative of 2x + 1, which is 2.",
   "C": "Bring the exponent 5 down too: 5·2 = 10.",
   "D": "Lower the exponent by one: 5 becomes 4."},
  check="diff((2*x+1)**5, x)")
Q("ab_302", 3, "medium", "What is d/dx ln(x² + 1)?", ["2x/(x² + 1)", "1/(x² + 1)", "2x·ln(x² + 1)", "1/(2x)"], "A",
  "d/dx ln(u) = u′/u. Here u = x² + 1 and u′ = 2x, so 2x/(x² + 1).",
  {"B": "Multiply by the derivative of the inside, 2x.",
   "C": "The derivative of ln is 1/u. ln doesn't stay in the answer.",
   "D": "Put the whole inside, x² + 1, in the denominator, and its derivative on top."},
  check="diff(log(x**2+1), x)")
Q("ab_303", 3, "medium", "For the circle x² + y² = 25, what is dy/dx at the point (3, 4)?", ["−3/4", "3/4", "−4/3", "4/3"], "A",
  "Differentiate: 2x + 2y·dy/dx = 0, so dy/dx = −x/y = −3/4.",
  {"B": "Moving 2x to the other side makes it negative: dy/dx = −x/y.",
   "C": "dy/dx = −x/y, so x goes on top: −3/4.",
   "D": "Both the sign and the fraction are flipped. dy/dx = −x/y."},
  check="idiff(x**2+y**2-25, y, x).subs({x: 3, y: 4})")
Q("ab_304", 3, "medium", "What is d/dx arctan(3x)?", ["3/(1 + 9x²)", "1/(1 + 9x²)", "3/(1 + 3x²)", "3/√(1 − 9x²)"], "A",
  "d/dx arctan(u) = u′/(1 + u²). With u = 3x: 3/(1 + 9x²).",
  {"B": "Multiply by the derivative of the inside, 3.",
   "C": "Square the whole inside: (3x)² = 9x², not 3x².",
   "D": "That's the pattern for arcsin, not arctan."},
  check="diff(atan(3*x), x)")
Q("ab_305", 3, "hard", "Let f(x) = x³ + x and let g be the inverse of f. What is g′(2)?", ["1/4", "1/13", "13", "4"], "A",
  "g′(2) = 1/f′(a) where f(a) = 2. Since 1³ + 1 = 2, a = 1. f′(x) = 3x² + 1, so f′(1) = 4 and g′(2) = 1/4.",
  {"B": "That evaluates f′ at x = 2. Use the x-value where f(x) = 2, which is x = 1.",
   "C": "That's f′(2). You need 1/f′(1).",
   "D": "That's f′(1). The inverse's slope is its reciprocal."},
  check="1/diff(x**3+x, x).subs(x, 1)")
Q("ab_306", 3, "medium", "If xy = 6, what is dy/dx?", ["−y/x", "y/x", "−x/y", "6/x"], "A",
  "Product rule on the left: y + x·dy/dx = 0, so dy/dx = −y/x.",
  {"B": "Moving y to the other side makes it negative.",
   "C": "Solve y + x·dy/dx = 0 for dy/dx: −y/x, not −x/y.",
   "D": "That's y itself (y = 6/x), not its derivative."},
  check="idiff(x*y-6, y, x)")
Q("ab_307", 3, "medium", "What is d/dx cos²(x)?", ["−2sin(x)cos(x)", "2cos(x)", "−2cos(x)", "2sin(x)cos(x)"], "A",
  "cos²x = (cos x)². Chain rule: 2cos x times (cos x)′ = −sin x, giving −2sin x cos x.",
  {"B": "Multiply by the derivative of cos x, which is −sin x.",
   "C": "The inside's derivative is −sin x, not −1.",
   "D": "The derivative of cos x is −sin x, so there's a minus sign."},
  check="diff(cos(x)**2, x)")
Q("ab_308", 3, "easy", "What is d/dx e³ˣ?", ["3e³ˣ", "e³ˣ", "3xe³ˣ", "e³ˣ/3"], "A",
  "Chain rule: e³ˣ times the derivative of 3x, which is 3.",
  {"B": "eˣ is its own derivative, but here the inside is 3x, so multiply by 3.",
   "C": "Multiply by the derivative of 3x (that's 3), not by 3x.",
   "D": "Dividing by 3 is what you do when integrating, not differentiating."},
  check="diff(exp(3*x), x)")

# ---------- Unit 4: Contextual Applications of Differentiation ----------
Q("ab_401", 4, "easy", "A particle's position is s(t) = t³ − 6t². What is its velocity at t = 2?", ["−12", "−16", "0", "12"], "A",
  "v(t) = s′(t) = 3t² − 12t. v(2) = 12 − 24 = −12.",
  {"B": "−16 is the position s(2) = 8 − 24. Velocity is the derivative.",
   "C": "v(2) = 3(4) − 12(2) = −12. Check the arithmetic.",
   "D": "The −12t term makes it negative: 12 − 24 = −12."},
  check="diff(t**3-6*t**2, t).subs(t, 2)")
Q("ab_402", 4, "medium", "A particle moves with position s(t) = t³ − 6t² + 9t for t ≥ 0. When is it at rest?",
  ["t = 1 and t = 3", "t = 0 and t = 3", "t = 2 only", "t = 3 only"], "A",
  "At rest means v(t) = 0. v(t) = 3t² − 12t + 9 = 3(t − 1)(t − 3), so t = 1 and t = 3.",
  {"B": "s(0) = 0 and s(3) = 0 are where the position is zero. At rest means velocity zero.",
   "C": "t = 2 is where the acceleration 6t − 12 is zero, not the velocity.",
   "D": "v = 3(t − 1)(t − 3) has two roots. Don't forget t = 1."})
Q("ab_403", 4, "medium", "For s(t) = t³ − 6t² + 9t, what is the acceleration at t = 2?", ["0", "−3", "6", "12"], "A",
  "v = 3t² − 12t + 9, a = 6t − 12. a(2) = 0.",
  {"B": "−3 is the velocity v(2) = 12 − 24 + 9. Acceleration is the second derivative.",
   "C": "a(t) = 6t − 12; don't drop the −12.",
   "D": "12 is just 6t at t = 2. Subtract 12."},
  check="diff(t**3-6*t**2+9*t, t, 2).subs(t, 2)")
Q("ab_404", 4, "medium", "Use the tangent line to f(x) = √x at x = 4 to estimate √4.1.", ["2.025", "2.05", "2.1", "2.0025"], "A",
  "f(4) = 2, f′(x) = 1/(2√x) so f′(4) = 1/4. L(4.1) = 2 + (1/4)(0.1) = 2.025.",
  {"B": "The slope at 4 is 1/(2·2) = 1/4, not 1/2.",
   "C": "Multiply the change in x (0.1) by the slope 1/4 before adding.",
   "D": "0.1 × 1/4 = 0.025, not 0.0025."},
  check="sqrt(4)+diff(sqrt(x), x).subs(x, 4)/10")
Q("ab_405", 4, "hard", "What is lim(x→0) (eˣ − 1 − x)/x²?", ["1/2", "1", "0", "Does not exist"], "A",
  "0/0, so use L'Hôpital: (eˣ − 1)/(2x), still 0/0. Again: eˣ/2 → 1/2.",
  {"B": "After two rounds of L'Hôpital the bottom is 2, giving 1/2.",
   "C": "The first L'Hôpital step still gives 0/0. Keep going.",
   "D": "Repeated L'Hôpital gives a finite limit, 1/2."},
  check="limit((exp(x)-1-x)/x**2, x, 0)")
Q("ab_406", 4, "medium",
  "A 10 ft ladder leans on a wall. The bottom slides away at 2 ft/s. How fast is the top sliding down when the bottom is 6 ft from the wall?",
  ["1.5 ft/s", "2 ft/s", "2.67 ft/s", "0.75 ft/s"], "A",
  "x² + y² = 100. When x = 6, y = 8. Differentiate: 2x·dx/dt + 2y·dy/dt = 0, so 6·2 + 8·dy/dt = 0 and dy/dt = −1.5. It slides down at 1.5 ft/s.",
  {"B": "The top and bottom don't move at the same rate; use x·dx/dt + y·dy/dt = 0.",
   "C": "That divides by 6 and multiplies by 8. Solve 6·2 + 8·dy/dt = 0: dy/dt = −12/8.",
   "D": "That's 6/8 without the factor dx/dt = 2."},
  check="6*2/sqrt(10**2-6**2)")
Q("ab_407", 4, "hard",
  "Water flows at 2π m³/min into an upside-down cone with radius 4 m and height 8 m. How fast is the water level rising when the water is 4 m deep? (V = (1/3)πr²h)",
  ["1/2 m/min", "1/6 m/min", "3/8 m/min", "1/32 m/min"], "A",
  "By similar triangles r = h/2, so V = (1/3)π(h/2)²h = πh³/12. dV/dt = (πh²/4)dh/dt. At h = 4: 2π = 4π·dh/dt, so dh/dt = 1/2.",
  {"B": "That comes from V = π(h/2)²h, which drops the 1/3.",
   "C": "That holds r fixed at 4. The radius of the water shrinks with the depth: r = h/2.",
   "D": "That uses r = 2h. From the cone's shape, r/h = 4/8, so r = h/2."},
  check="2*pi/(pi*4**2/4)")

# ---------- Unit 5: Analytical Applications of Differentiation ----------
Q("ab_501", 5, "easy", "For f(x) = x² on [1, 3], what value of c satisfies the Mean Value Theorem?", ["2", "1.5", "4", "√5"], "A",
  "Average slope: (9 − 1)/(3 − 1) = 4. Set f′(c) = 2c = 4, so c = 2.",
  {"B": "Set f′(c) equal to the average slope 4: 2c = 4.", "C": "4 is the average slope itself. c is where f′(c) = 4.",
   "D": "√5 makes f(c) = 5 (the average of the y-values). The MVT is about slopes."},
  check="solve(2*x-(9-1)/(3-1), x)[0]")
Q("ab_502", 5, "medium", "On which intervals is f(x) = x³ − 3x increasing?",
  ["x < −1 or x > 1", "−1 < x < 1", "x > 0", "all real x"], "A",
  "f′(x) = 3x² − 3 = 3(x − 1)(x + 1). It's positive when x < −1 or x > 1.",
  {"B": "f′ is negative between −1 and 1, so f is decreasing there.",
   "C": "Test x = 0.5: f′ = 3(0.25) − 3 < 0. f decreases on part of x > 0.",
   "D": "f′ is negative between −1 and 1."})
Q("ab_503", 5, "medium", "At what x does f(x) = x³ − 6x² + 5 have an inflection point?", ["2", "0", "4", "6"], "A",
  "f″(x) = 6x − 12 = 0 at x = 2, and f″ changes sign there.",
  {"B": "x = 0 is a critical point (f′ = 0), not where concavity changes.",
   "C": "x = 4 is the other critical point. Inflection points come from f″.",
   "D": "Solve 6x − 12 = 0: x = 2."},
  check="solve(diff(x**3-6*x**2+5, x, 2), x)[0]")
Q("ab_504", 5, "medium", "What is the absolute maximum value of f(x) = x³ − 3x² on [−1, 4]?", ["16", "0", "4", "−4"], "A",
  "Critical points: f′ = 3x² − 6x = 0 at x = 0, 2. Check all: f(−1) = −4, f(0) = 0, f(2) = −4, f(4) = 16. The largest is 16.",
  {"B": "0 is a relative maximum, but the endpoint x = 4 gives more.",
   "C": "Check the endpoints too: f(4) = 64 − 48 = 16.",
   "D": "−4 is the absolute minimum."},
  check="Max((x**3-3*x**2).subs(x, -1), (x**3-3*x**2).subs(x, 0), (x**3-3*x**2).subs(x, 2), (x**3-3*x**2).subs(x, 4))")
Q("ab_505", 5, "hard", "If f′(x) = (x − 1)²(x + 2), where does f have a relative minimum?",
  ["x = −2 only", "x = 1 only", "x = −2 and x = 1", "No relative minimum"], "A",
  "f′ changes from negative to positive at x = −2 (relative min). At x = 1, (x − 1)² ≥ 0 so f′ stays positive on both sides: no extremum.",
  {"B": "(x − 1)² doesn't change sign, so f′ doesn't change sign at x = 1.",
   "C": "Only sign changes of f′ give extrema. At x = 1 there isn't one.",
   "D": "f′ goes from negative to positive at x = −2."})
Q("ab_506", 5, "medium", "If f″(x) = x² − 4, on which interval is f concave down?",
  ["−2 < x < 2", "x < −2 or x > 2", "x > 0", "x < 0"], "A",
  "Concave down where f″ < 0: x² − 4 < 0 means −2 < x < 2.",
  {"B": "There f″ > 0, so f is concave up.", "C": "At x = 3, f″ = 5 > 0, concave up.",
   "D": "At x = −3, f″ = 5 > 0, concave up."})
Q("ab_507", 5, "hard", "What is the x-coordinate of the point on y = √x closest to (3, 0)?", ["2.5", "3", "2", "3.5"], "A",
  "Minimize distance squared: D = (x − 3)² + (√x)² = (x − 3)² + x. D′ = 2(x − 3) + 1 = 0 gives x = 2.5.",
  {"B": "The point directly above (3, 0) isn't the closest because the curve is sloped.",
   "C": "The derivative of x is 1, not 2: 2(x − 3) + 1 = 0.",
   "D": "Sign error: 2(x − 3) + 1 = 0 gives x = 2.5."},
  check="solve(diff((x-3)**2+x, x), x)[0]")
Q("ab_508", 5, "easy", "f′(c) = 0 and f″(c) > 0. What happens at x = c?",
  ["f has a relative minimum", "f has a relative maximum", "f has an inflection point", "Nothing can be concluded"], "A",
  "Second derivative test: a flat point where the curve is concave up is the bottom of a valley.",
  {"B": "A maximum needs f″(c) < 0 (concave down).",
   "C": "An inflection point needs f″ to change sign, and f′(c) = 0 isn't required.",
   "D": "The test only fails when f″(c) = 0."})

# ---------- Unit 6: Integration and Accumulation of Change ----------
Q("ab_601", 6, "easy", "What is ∫₀² 3x² dx?", ["8", "12", "6", "4"], "A",
  "Antiderivative x³. Evaluate: 2³ − 0³ = 8.",
  {"B": "12 is 3x² at x = 2, the integrand's value, not the integral.",
   "C": "The antiderivative of 3x² is x³ (3·x³/3).", "D": "Evaluate x³ at 2: 8, not 4."},
  check="integrate(3*x**2, (x, 0, 2))")
Q("ab_602", 6, "medium", "What is ∫ cos(2x) dx?", ["(1/2)sin(2x) + C", "2sin(2x) + C", "sin(2x) + C", "−(1/2)sin(2x) + C"], "A",
  "Let u = 2x, du = 2dx. ∫cos(u)·du/2 = (1/2)sin(2x) + C. Check: the derivative is cos(2x).",
  {"B": "Differentiating 2sin(2x) gives 4cos(2x). Divide by the 2, don't multiply.",
   "C": "The derivative of sin(2x) is 2cos(2x), twice too big.",
   "D": "The antiderivative of cos is +sin, not −sin."},
  check="cos(2*x)", antideriv=True)
Q("ab_603", 6, "medium", "What is ∫ 2x(x² + 1)³ dx?", ["(x² + 1)⁴/4 + C", "(x² + 1)⁴ + C", "x²(x² + 1)⁴/4 + C", "(x² + 1)⁴/2 + C"], "A",
  "u = x² + 1, du = 2x dx. ∫u³ du = u⁴/4 + C.",
  {"B": "Divide by the new exponent 4.", "C": "The 2x is used up as du. Don't integrate it separately.",
   "D": "∫u³ du = u⁴/4. The 2x is exactly du, so no extra factor of 2."},
  check="2*x*(x**2+1)**3", antideriv=True)
Q("ab_604", 6, "medium", "Find the left Riemann sum for f(x) = x² on [0, 2] using 4 equal subintervals.",
  ["1.75", "3.75", "2.75", "3.5"], "A",
  "Width 0.5. Left endpoints 0, 0.5, 1, 1.5: (0 + 0.25 + 1 + 2.25)(0.5) = 1.75.",
  {"B": "That's the right sum (endpoints 0.5 to 2).", "C": "That's the trapezoid estimate, the average of the left and right sums.",
   "D": "Multiply the sum of heights, 3.5, by the width 0.5."},
  check="summation((k/2)**2/2, (k, 0, 3))")
Q("ab_605", 6, "hard", "What is d/dx ∫₀^(x²) sin(t) dt?", ["2x·sin(x²)", "sin(x²)", "2x·cos(x²)", "−cos(x²) + 1"], "A",
  "FTC with the chain rule: plug the upper limit into the integrand and multiply by its derivative: sin(x²)·2x.",
  {"B": "The upper limit is x², so multiply by its derivative 2x.",
   "C": "FTC gives back the integrand, sin, evaluated at x². It doesn't turn into cos.",
   "D": "That's the integral's value. The question asks for its derivative."},
  check="diff(integrate(sin(t), (t, 0, x**2)), x)")
Q("ab_606", 6, "medium", "f(1) = 5 and ∫₁⁴ f′(x) dx = 7. What is f(4)?", ["12", "7", "2", "35"], "A",
  "∫₁⁴ f′(x) dx = f(4) − f(1). So f(4) = 5 + 7 = 12.",
  {"B": "7 is the change in f, not f(4) itself.", "C": "The integral is f(4) − f(1), so add: 5 + 7.",
   "D": "Add the change to the starting value; don't multiply."},
  check="5+7")
Q("ab_607", 6, "hard", "What is the average value of f(x) = x² on [0, 3]?", ["3", "9", "4.5", "1"], "A",
  "Average value = (1/(3 − 0))∫₀³ x² dx = (1/3)(9) = 3.",
  {"B": "9 is the integral. Divide by the interval length 3.", "C": "That averages f(0) = 0 and f(3) = 9. Use the integral.",
   "D": "∫₀³ x² dx = 27/3 = 9; then 9/3 = 3."},
  check="integrate(x**2, (x, 0, 3))/3")

# ---------- Unit 7: Differential Equations ----------
Q("ab_701", 7, "easy", "Which function is a solution of dy/dx = 3y?", ["y = 5e³ˣ", "y = 3eˣ", "y = 3x²", "y = e³ˣ + 1"], "A",
  "y = 5e³ˣ gives y′ = 15e³ˣ = 3(5e³ˣ) = 3y. ✓",
  {"B": "y′ = 3eˣ = y, not 3y.", "C": "y′ = 6x, which isn't 3(3x²).",
   "D": "y′ = 3e³ˣ but 3y = 3e³ˣ + 3. The +1 breaks it."})
Q("ab_702", 7, "medium", "Solve dy/dx = xy with y(0) = 2.", ["y = 2e^(x²/2)", "y = 2eˣ", "y = e^(x²/2) + 1", "y = 2 + x²/2"], "A",
  "Separate: dy/y = x dx. ln|y| = x²/2 + C, so y = Ae^(x²/2). y(0) = 2 gives A = 2.",
  {"B": "∫x dx = x²/2, so the exponent is x²/2.", "C": "The constant multiplies (y = Ae^(x²/2)); it doesn't add.",
   "D": "That integrates x but forgets that y is on the right side too. Separate variables first."})
Q("ab_703", 7, "medium", "For dy/dx = x − y, what is the slope in the slope field at (2, 1)?", ["1", "−1", "3", "2"], "A",
  "Plug in x = 2, y = 1: 2 − 1 = 1.",
  {"B": "That's y − x. The equation is x − y.", "C": "That's x + y.", "D": "That's x alone."},
  check="2-1")
Q("ab_704", 7, "medium", "A population starts at 300 and doubles every 5 hours. What is it after 15 hours?", ["2400", "900", "1800", "4800"], "A",
  "15 hours is 3 doubling periods: 300·2³ = 2400.",
  {"B": "That triples it. Doubling three times multiplies by 2³ = 8.", "C": "That multiplies by 2 × 3. Doubling three times multiplies by 2 × 2 × 2 = 8.",
   "D": "That's 4 doublings. 15/5 = 3."},
  check="300*2**3")
Q("ab_705", 7, "hard", "Solve dy/dx = y² with y(0) = 1. What is y(0.5)?", ["2", "1.5", "0.5", "1.25"], "A",
  "Separate: dy/y² = dx, so −1/y = x + C. y(0) = 1 gives C = −1, so y = 1/(1 − x). y(0.5) = 2.",
  {"B": "That's one Euler step: 1 + 0.5·1² = 1.5. The exact solution is y = 1/(1 − x).",
   "C": "Sign check: −1/y = x − 1 gives y = 1/(1 − x), which grows.",
   "D": "∫dy/y² = −1/y, not ln y. Redo the separation."},
  check="1/(1-Rational(1, 2))")
Q("ab_706", 7, "medium", "A drink cools by Newton's law: dT/dt = −k(T − 20), k > 0, starting at 90°. What happens as t → ∞?",
  ["T approaches 20", "T approaches 0", "T decreases without bound", "T approaches 90"], "A",
  "The solution is T = 20 + 70e^(−kt). The exponential term dies out, leaving 20 (room temperature).",
  {"B": "The rate is zero when T = 20, not 0. That's where it levels off.",
   "C": "As T nears 20 the rate dT/dt nears 0, so cooling slows down.",
   "D": "T starts at 90 and moves away from it."})
Q("ab_707", 7, "hard", "If dy/dx = 2y and y(0) = 3, what is y(ln 2)?", ["12", "6", "3e²", "24"], "A",
  "y = 3e^(2x). y(ln 2) = 3e^(2 ln 2) = 3·2² = 12.",
  {"B": "e^(2 ln 2) = 4, not 2.", "C": "Plug in x = ln 2, not x = 1.", "D": "3·4 = 12."},
  check="3*exp(2*log(2))")
Q("ab_708", 7, "easy", "What is the general solution of dy/dx = 6x²?", ["y = 2x³ + C", "y = 12x + C", "y = 6x³ + C", "y = 3x² + C"], "A",
  "Integrate: ∫6x² dx = 2x³ + C.",
  {"B": "That differentiates 6x². Integrate instead.", "C": "Divide by the new exponent: 6x³/3 = 2x³.",
   "D": "Raise the exponent by one: x² becomes x³."},
  check="6*x**2", antideriv=True)

# ---------- Unit 8: Applications of Integration ----------
Q("ab_801", 8, "easy", "What is the area under y = 2x from x = 0 to x = 3?", ["9", "6", "18", "3"], "A",
  "∫₀³ 2x dx = x² from 0 to 3 = 9. (It's a triangle: (1/2)(3)(6) = 9.)",
  {"B": "6 is the height at x = 3, not the area.", "C": "That's base × height without the 1/2.",
   "D": "∫2x dx = x², so evaluate 3² = 9."},
  check="integrate(2*x, (x, 0, 3))")
Q("ab_802", 8, "medium", "What is the area between y = x² and y = 4?", ["32/3", "16/3", "8", "64/3"], "A",
  "They meet at x = ±2. Area = ∫₋₂² (4 − x²) dx = [4x − x³/3] from −2 to 2 = 16/3 − (−16/3) = 32/3.",
  {"B": "That's only from 0 to 2. The region goes from −2 to 2.", "C": "∫₋₂² x² dx = 16/3. Subtract it from the rectangle 16.",
   "D": "Subtract the parabola's area: 16 − 16/3 = 32/3."},
  check="integrate(4-x**2, (x, -2, 2))")
Q("ab_803", 8, "medium", "The region under y = x from 0 to 2 is spun around the x-axis. What is the volume?", ["8π/3", "4π", "2π", "16π/3"], "A",
  "Disks: V = π∫₀² x² dx = π(8/3) = 8π/3.",
  {"B": "Use disks: π∫₀² x² dx = 8π/3.", "C": "2π is π times the area of the triangle. Use π∫r² dx.",
   "D": "That's a shell-method volume about the y-axis."},
  check="pi*integrate(x**2, (x, 0, 2))")
Q("ab_804", 8, "medium", "A particle has velocity v(t) = t² − 4. What is its displacement from t = 0 to t = 3?", ["−3", "23/3", "3", "9"], "A",
  "Displacement = ∫₀³ (t² − 4) dt = 9 − 12 = −3.",
  {"B": "23/3 is the total distance (adds up the backward part as positive).",
   "C": "The integral is negative: t³/3 − 4t at 3 is 9 − 12.", "D": "Don't forget the −4t term."},
  check="integrate(t**2-4, (t, 0, 3))")
Q("ab_805", 8, "hard", "A particle has velocity v(t) = t² − 4. What total distance does it travel from t = 0 to t = 3?", ["23/3", "−3", "3", "16/3"], "A",
  "v < 0 on [0, 2) and v > 0 on (2, 3]. Distance = ∫₀² (4 − t²) dt + ∫₂³ (t² − 4) dt = 16/3 + 7/3 = 23/3.",
  {"B": "That's displacement. Distance can't be negative.", "C": "Split at t = 2 where the particle turns around, then add the two parts as positives.",
   "D": "That's only the backward part, 0 ≤ t ≤ 2."},
  check="integrate(4-t**2, (t, 0, 2))+integrate(t**2-4, (t, 2, 3))")
Q("ab_806", 8, "hard", "The region between y = x and y = x² is spun around the x-axis. What is the volume?", ["2π/15", "π/30", "π/6", "8π/15"], "A",
  "Washers: V = π∫₀¹ (x² − x⁴) dx = π(1/3 − 1/5) = 2π/15. (Outer radius x, inner radius x².)",
  {"B": "That squares the difference, (x − x²)². Washers subtract the squares: x² − (x²)².",
   "C": "That's π times the area. The radii must be squared.",
   "D": "Subtract the inner disk: x² − x⁴, not x² + x⁴."},
  check="pi*integrate(x**2-x**4, (x, 0, 1))")
Q("ab_807", 8, "medium",
  "A solid's base is the region under y = √x from x = 0 to x = 4. Cross sections perpendicular to the x-axis are squares. What is its volume?",
  ["8", "16", "8π", "16/3"], "A",
  "Side = √x, so area = x. V = ∫₀⁴ x dx = 8.",
  {"B": "∫₀⁴ x dx = 16/2 = 8.", "C": "Square cross sections have no π. That's for circles.",
   "D": "That's the area of the base, ∫√x dx. Integrate the cross-section area, (√x)²."},
  check="integrate(x, (x, 0, 4))")
