"""AP Calculus BC-only questions (BC also gets every AB unit; see aee/ap.py bank())."""
SUBJECT = "ap_calculus_bc"
UNITS = {7: "Differential Equations", 8: "Applications of Integration"}
QUESTIONS = []


def Q(id, unit, difficulty, prompt, choices, answer, explanation, why_wrong, check=None, antideriv=False):
    QUESTIONS.append(dict(id=id, unit=unit, difficulty=difficulty, prompt=prompt, choices=choices, answer=answer,
                          explanation=explanation, why_wrong=why_wrong, check=check, antideriv=antideriv))


# ---------- Unit 6 (BC topics): integration by parts, partial fractions, improper integrals ----------
Q("bc_601", 6, "medium", "What is ∫ xeˣ dx?", ["xeˣ − eˣ + C", "xeˣ + eˣ + C", "(x²/2)eˣ + C", "eˣ + C"], "A",
  "By parts with u = x, dv = eˣdx: uv − ∫v du = xeˣ − ∫eˣ dx = xeˣ − eˣ + C.",
  {"B": "Integration by parts subtracts ∫v du: xeˣ − eˣ.",
   "C": "You can't integrate each factor separately. Use parts.",
   "D": "The derivative of eˣ is eˣ, not xeˣ. Use parts."},
  check="x*exp(x)", antideriv=True)
Q("bc_602", 6, "medium", "What is ∫₂³ 1/(x(x − 1)) dx?", ["ln(4/3)", "ln(3/2)", "ln(2)", "ln(3)"], "A",
  "Partial fractions: 1/(x(x − 1)) = 1/(x − 1) − 1/x. Integrate: ln|x − 1| − ln|x| from 2 to 3 = (ln 2 − ln 3) − (0 − ln 2) = ln(4/3).",
  {"B": "That's only the −ln|x| part, flipped. Include both pieces.",
   "C": "That's only the ln|x − 1| part. Subtract ln|x| from 2 to 3 as well.",
   "D": "Split into 1/(x − 1) − 1/x first, then evaluate both."},
  check="integrate(1/(x*(x-1)), (x, 2, 3))")
Q("bc_603", 6, "hard", "What is ∫₀¹ 1/√x dx?", ["2", "1", "1/2", "The integral diverges"], "A",
  "Improper at 0: lim(a→0⁺) [2√x] from a to 1 = 2 − 0 = 2.",
  {"B": "The antiderivative of x^(−1/2) is 2x^(1/2), so the value is 2.",
   "C": "Raise the exponent: −1/2 + 1 = 1/2, then divide by 1/2 (multiply by 2).",
   "D": "1/√x blows up at 0, but slowly enough that the area is finite."},
  check="integrate(1/sqrt(x), (x, 0, 1))")
Q("bc_604", 6, "medium", "Which improper integral converges?",
  ["∫₁^∞ 1/x² dx", "∫₁^∞ 1/x dx", "∫₁^∞ 1/√x dx", "∫₁^∞ 1 dx"], "A",
  "∫₁^∞ 1/xᵖ dx converges only when p > 1. Only 1/x² has p > 1 (its value is 1).",
  {"B": "p = 1: ln x grows without bound.", "C": "p = 1/2 < 1: 2√x grows without bound.",
   "D": "The area under a constant 1 out to infinity is infinite."})
Q("bc_605", 6, "hard", "What is ∫₀^(π/2) x·cos(x) dx?", ["π/2 − 1", "π/2", "π/2 + 1", "1"], "A",
  "Parts: u = x, dv = cos x dx. x sin x − ∫sin x dx = x sin x + cos x. From 0 to π/2: (π/2 + 0) − (0 + 1) = π/2 − 1.",
  {"B": "Evaluate the cos x term too: it contributes 0 − 1 = −1.",
   "C": "∫sin x dx = −cos x, so subtracting it gives +cos x; at the limits that's −1, not +1.",
   "D": "That's only the cos x part, with the sign flipped. Include x sin x = π/2."},
  check="integrate(x*cos(x), (x, 0, pi/2))")

# ---------- Unit 7 (BC topics): Euler's method, logistic growth ----------
Q("bc_701", 7, "medium", "Use Euler's method with step 0.5 to estimate y(1) if dy/dx = x + y and y(0) = 1.",
  ["2.5", "2", "3", "3.44"], "A",
  "Step 1: y(0.5) ≈ 1 + 0.5(0 + 1) = 1.5. Step 2: y(1) ≈ 1.5 + 0.5(0.5 + 1.5) = 2.5.",
  {"B": "Recompute the slope at the new point: at (0.5, 1.5) it's 2, not 1.",
   "C": "Each step adds (step size)·(slope) = 0.5·slope, not the slope itself.",
   "D": "3.44 is close to the exact value 2e − 2. Euler's method with two steps gives 2.5."},
  check="1.5+0.5*(0.5+1.5)")
Q("bc_702", 7, "hard", "A population follows dP/dt = 0.4P(1 − P/500) with P(0) = 100. At what population is it growing fastest?",
  ["250", "500", "100", "200"], "A",
  "Logistic growth is fastest at half the carrying capacity: 500/2 = 250.",
  {"B": "500 is the carrying capacity, where growth stops.",
   "C": "100 is where it starts. The rate keeps rising until P = 250.",
   "D": "Maximize 0.4P(1 − P/500): the vertex of this parabola is at P = 250."})

# ---------- Unit 8 (BC topic): arc length ----------
Q("bc_801", 8, "hard", "What is the length of the curve y = (2/3)x^(3/2) from x = 0 to x = 3?", ["14/3", "2√3", "16/3", "7/3"], "A",
  "y′ = √x. Length = ∫₀³ √(1 + x) dx = (2/3)(1 + x)^(3/2) from 0 to 3 = (2/3)(8 − 1) = 14/3.",
  {"B": "That's the height y(3). Arc length needs ∫√(1 + (y′)²) dx.",
   "C": "(2/3)(8) = 16/3 forgets to subtract the value at x = 0, (2/3)(1).",
   "D": "Integrate (1 + x)^(1/2): multiply by 2/3, don't take half."},
  check="integrate(sqrt(1+x), (x, 0, 3))")

# ---------- Unit 9: Parametric, polar, vector-valued ----------
Q("bc_901", 9, "easy", "If x = t² and y = t³, what is dy/dx at t = 2?", ["3", "12", "1/3", "4"], "A",
  "dy/dx = (dy/dt)/(dx/dt) = 3t²/(2t). At t = 2: 12/4 = 3.",
  {"B": "12 is dy/dt. Divide by dx/dt = 4.", "C": "That's (dx/dt)/(dy/dt), flipped.", "D": "4 is dx/dt."},
  check="diff(t**3, t).subs(t, 2)/diff(t**2, t).subs(t, 2)")
Q("bc_902", 9, "medium", "A particle moves with x = 3cos(t), y = 3sin(t). What is its speed?", ["3", "9", "6", "1"], "A",
  "Speed = √((dx/dt)² + (dy/dt)²) = √(9sin²t + 9cos²t) = 3.",
  {"B": "Take the square root: √9 = 3.", "C": "Speed isn't |dx/dt| + |dy/dt|. Use the Pythagorean form.",
   "D": "The 3 multiplies both derivatives, so the speed is 3."},
  check="sqrt(9*sin(t)**2+9*cos(t)**2)")
Q("bc_903", 9, "medium", "What is the graph of the polar equation r = 2cos(θ)?",
  ["A circle of radius 1 centered at (1, 0)", "A circle of radius 2 centered at the origin",
   "A line through the origin", "A cardioid"], "A",
  "Multiply by r: r² = 2r cos θ, so x² + y² = 2x, which is (x − 1)² + y² = 1.",
  {"B": "That's r = 2. Here r changes with θ.", "C": "A line through the origin is θ = constant.",
   "D": "A cardioid looks like r = 1 + cos θ."})
Q("bc_904", 9, "hard", "What is the area enclosed by r = 2sin(θ)?", ["π", "2π", "4π", "π/2"], "A",
  "Area = (1/2)∫₀^π (2sin θ)² dθ = 2∫₀^π sin²θ dθ = 2(π/2) = π. (It's a circle of radius 1.)",
  {"B": "Polar area has a factor of 1/2: (1/2)∫r² dθ.", "C": "Square r: r² = 4sin²θ, then multiply by 1/2 and integrate.",
   "D": "The circle traces once for θ from 0 to π, not 0 to π/2."},
  check="integrate(4*sin(t)**2, (t, 0, pi))/2")
Q("bc_905", 9, "medium", "A particle's position is ⟨t², 2t⟩. What is its speed at t = 1?", ["2√2", "4", "2", "√5"], "A",
  "Velocity ⟨2t, 2⟩ = ⟨2, 2⟩ at t = 1. Speed = √(4 + 4) = 2√2.",
  {"B": "Speed is √(2² + 2²), not 2 + 2.", "C": "That's only one component.",
   "D": "√5 is the distance from the origin at t = 1 (position ⟨1, 2⟩), not the speed."},
  check="sqrt(2**2+2**2)")
Q("bc_906", 9, "hard", "What is the slope dy/dx of the polar curve r = θ at θ = π/2?", ["−2/π", "2/π", "π/2", "0"], "A",
  "x = θcos θ, y = θsin θ. dy/dθ = sin θ + θcos θ = 1 at π/2. dx/dθ = cos θ − θsin θ = −π/2. Slope = 1/(−π/2) = −2/π.",
  {"B": "dx/dθ = cos θ − θsin θ is negative here: −π/2.", "C": "π/2 is r at that angle, not the slope.",
   "D": "dy/dθ = sin θ + θcos θ = 1 at π/2, not 0."},
  check="((sin(t)+t*cos(t))/(cos(t)-t*sin(t))).subs(t, pi/2)")

# ---------- Unit 10: Infinite Sequences and Series ----------
Q("bc_1001", 10, "easy", "What is the sum of Σ (1/3)ⁿ for n = 0 to ∞?", ["3/2", "1/3", "3", "1/2"], "A",
  "Geometric with first term 1 and ratio 1/3: 1/(1 − 1/3) = 3/2.",
  {"B": "That's the ratio, not the sum.", "C": "a/(1 − r) = 1/(2/3) = 3/2, not 1/(1/3).",
   "D": "That's the sum starting at n = 1: (1/3)/(1 − 1/3)."},
  check="summation(Rational(1, 3)**n, (n, 0, oo))")
Q("bc_1002", 10, "medium", "Which series converges?", ["Σ 1/n²", "Σ 1/n", "Σ 1/√n", "Σ n/(n + 1)"], "A",
  "p-series Σ 1/nᵖ converges when p > 1. Only 1/n² qualifies.",
  {"B": "The harmonic series (p = 1) diverges.", "C": "p = 1/2 ≤ 1, so it diverges.",
   "D": "The terms approach 1, not 0, so it fails the nth-term test."})
Q("bc_1003", 10, "medium", "What is the coefficient of x³ in the Maclaurin series for sin(x)?", ["−1/6", "1/6", "−1/3", "1/2"], "A",
  "sin x = x − x³/3! + x⁵/5! − ⋯, so the x³ coefficient is −1/6.",
  {"B": "The signs alternate: the x³ term is negative.", "C": "Divide by 3! = 6, not 3.",
   "D": "That's a coefficient of cos x's x² term (with the wrong sign), not sin x's x³."},
  check="series(sin(x), x, 0, 5).removeO().coeff(x, 3)")
Q("bc_1004", 10, "hard", "What is the radius of convergence of Σ (x − 2)ⁿ/3ⁿ?", ["3", "1/3", "2", "1"], "A",
  "It's geometric with ratio (x − 2)/3. It converges when |x − 2|/3 < 1, i.e. |x − 2| < 3.",
  {"B": "Solve |x − 2|/3 < 1 for |x − 2|: multiply by 3.", "C": "2 is the center, not the radius.",
   "D": "That would be Σ (x − 2)ⁿ. The 3ⁿ widens the interval."})
Q("bc_1005", 10, "hard",
  "You estimate Σ (−1)ⁿ⁺¹/n² (n = 1 to ∞) using its first 4 terms. What bound does the alternating series error bound give?",
  ["1/25", "1/16", "1/5", "1/125"], "A",
  "For an alternating series with decreasing terms, the error is at most the first term left out: the 5th, 1/5² = 1/25.",
  {"B": "1/16 is the 4th term, which you included. Use the next one.", "C": "Square the 5: the term is 1/n².",
   "D": "The terms are 1/n², so the 5th is 1/25, not 1/5³."},
  check="Rational(1, 25)")
Q("bc_1006", 10, "medium", "What is the 2nd-degree Taylor polynomial for ln(x) centered at x = 1?",
  ["(x − 1) − (x − 1)²/2", "(x − 1) + (x − 1)²/2", "1 + (x − 1) − (x − 1)²/2", "x − x²/2"], "A",
  "f(1) = 0, f′(1) = 1, f″(1) = −1. P₂ = 0 + 1(x − 1) + (−1/2)(x − 1)².",
  {"B": "f″(x) = −1/x², so the x² coefficient is negative.", "C": "ln 1 = 0, so there's no constant term.",
   "D": "Center at 1: use powers of (x − 1), not x."},
  check="series(log(x), x, 1, 3).removeO()")
