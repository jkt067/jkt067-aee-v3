"""AP Physics C: Mechanics questions. g = 9.8 m/s² throughout."""
SUBJECT = "ap_physics_c_mech"
QUESTIONS = []


def Q(id, unit, difficulty, prompt, choices, answer, explanation, why_wrong, check=None, antideriv=False):
    QUESTIONS.append(dict(id=id, unit=unit, difficulty=difficulty, prompt=prompt, choices=choices, answer=answer,
                          explanation=explanation, why_wrong=why_wrong, check=check, antideriv=antideriv))


G = "Use g = 9.8 m/s²."

# ---------- Unit 1: Kinematics ----------
Q("pm_101", 1, "easy", "A car starts from rest and accelerates at 3 m/s² for 4 s. How far does it go?", ["24 m", "12 m", "48 m", "6 m"], "A",
  "x = ½at² = ½(3)(4²) = 24 m.",
  {"B": "12 m/s is its final speed, not the distance.", "C": "Don't forget the ½ in ½at².",
   "D": "Square the time: t² = 16."},
  check="Rational(1, 2)*3*4**2")
Q("pm_102", 1, "medium", "A particle's position is x(t) = 4t³ − 2t (meters, seconds). What is its acceleration at t = 1 s?",
  ["24 m/s²", "10 m/s²", "12 m/s²", "2 m/s²"], "A",
  "v = 12t² − 2, a = 24t. At t = 1, a = 24 m/s².",
  {"B": "10 m/s is the velocity at t = 1. Differentiate again.", "C": "The second derivative of 4t³ is 24t, not 12t.",
   "D": "2 m is the position at t = 1."},
  check="diff(4*t**3-2*t, t, 2).subs(t, 1)")
Q("pm_103", 1, "medium", f"A ball is thrown straight up at 19.6 m/s. How long until it reaches the top? {G}", ["2 s", "4 s", "1 s", "9.8 s"], "A",
  "At the top v = 0: 0 = 19.6 − 9.8t, so t = 2 s.",
  {"B": "4 s is the full trip up and back down.", "C": "Divide 19.6 by 9.8: 2 s.",
   "D": "Divide the speed by g; don't use g itself as the time."},
  check="19.6/9.8")
Q("pm_104", 1, "medium", "An object has velocity v(t) = 3t² m/s and starts at x = 2 m. Where is it at t = 2 s?", ["10 m", "8 m", "12 m", "14 m"], "A",
  "x(t) = 2 + ∫₀ᵗ 3t² dt = 2 + t³. At t = 2: 10 m.",
  {"B": "8 m is the displacement. Add the starting position, 2 m.", "C": "12 m/s is the velocity at t = 2.",
   "D": "That adds v(2) = 12 to the start. Integrate the velocity instead."},
  check="2+integrate(3*t**2, (t, 0, 2))")
Q("pm_105", 1, "hard", f"A ball rolls off a 20 m cliff at 15 m/s horizontally. How far from the base does it land? {G}",
  ["30.3 m", "21.4 m", "60.6 m", "15 m"], "A",
  "Fall time: 20 = ½(9.8)t², t = 2.02 s. Horizontal distance = 15 × 2.02 = 30.3 m.",
  {"B": "That uses t = √(20/9.8). The fall formula is y = ½gt², so t = √(2·20/9.8).",
   "C": "Horizontal speed stays 15 m/s; don't double the distance.", "D": "That assumes a 1 s fall."},
  check="15*sqrt(2*20/9.8)")
Q("pm_106", 1, "easy", "What does the area under a velocity–time graph tell you?", ["The displacement", "The acceleration", "The speed", "The jerk"], "A",
  "Area = ∫v dt = Δx, the displacement.",
  {"B": "Acceleration is the slope of a velocity–time graph, not the area.",
   "C": "The height of the graph is the velocity; the area adds it up over time.",
   "D": "Jerk is the rate of change of acceleration, unrelated to this area."})
Q("pm_107", 1, "hard", "A particle has a(t) = 6t m/s², v(0) = 2 m/s, x(0) = 0. Where is it at t = 2 s?", ["12 m", "8 m", "10 m", "16 m"], "A",
  "v = 3t² + 2, x = t³ + 2t. x(2) = 8 + 4 = 12 m.",
  {"B": "That's t³ alone. Include the 2t from the starting velocity.", "C": "v(2) = 14 m/s; x(2) = 8 + 4 = 12 m.",
   "D": "Integrate 3t² to t³ (not 2t³)."},
  check="integrate(3*t**2+2, (t, 0, 2))")

# ---------- Unit 2: Newton's Laws of Motion ----------
Q("pm_201", 2, "easy", "A 20 N force pushes a 5 kg box on a frictionless floor. What is its acceleration?", ["4 m/s²", "100 m/s²", "0.25 m/s²", "20 m/s²"], "A",
  "a = F/m = 20/5 = 4 m/s².",
  {"B": "That multiplies F and m. a = F/m.", "C": "That's m/F, upside down.", "D": "20 N is the force, not the acceleration."},
  check="20/5")
Q("pm_202", 2, "medium", f"A block slides down a frictionless 30° ramp. What is its acceleration? {G}", ["4.9 m/s²", "8.49 m/s²", "9.8 m/s²", "2.45 m/s²"], "A",
  "Along the ramp: a = g sin 30° = 9.8 × 0.5 = 4.9 m/s².",
  {"B": "That's g cos 30°, the part of gravity pressing into the ramp.", "C": "Only the component along the ramp accelerates it.",
   "D": "sin 30° = 0.5, so a = 4.9, not half of that."},
  check="9.8*sin(pi/6)")
Q("pm_203", 2, "medium", f"An Atwood machine hangs 3 kg and 5 kg masses over a light pulley. What is the acceleration? {G}",
  ["2.45 m/s²", "9.8 m/s²", "3.92 m/s²", "6.53 m/s²"], "A",
  "a = (m₂ − m₁)g/(m₁ + m₂) = (2)(9.8)/8 = 2.45 m/s².",
  {"B": "The heavier side is slowed by the lighter one; it's not free fall.",
   "C": "Divide by the total mass, 8 kg, not 5 kg.", "D": "That divides by the 3 kg mass. Divide by the total, 8 kg."},
  check="(5-3)*9.8/8")
Q("pm_204", 2, "medium", f"A 60 kg person rides an elevator accelerating upward at 2 m/s². What normal force does the floor exert? {G}",
  ["708 N", "588 N", "468 N", "120 N"], "A",
  "N − mg = ma, so N = m(g + a) = 60(11.8) = 708 N.",
  {"B": "588 N is the weight; the floor pushes harder when accelerating up.", "C": "That's m(g − a), for accelerating down.",
   "D": "120 N is only the net force, ma."},
  check="60*(9.8+2)")
Q("pm_205", 2, "hard", f"A 4 kg block is pulled by a 30 N horizontal force. μk = 0.25. What is its acceleration? {G}",
  ["5.05 m/s²", "7.5 m/s²", "2.45 m/s²", "10.05 m/s²"], "A",
  "Friction = μmg = 0.25(4)(9.8) = 9.8 N. a = (30 − 9.8)/4 = 5.05 m/s².",
  {"B": "Subtract friction before dividing by mass.", "C": "That's the friction force divided by mass.",
   "D": "Friction opposes the motion; subtract it."},
  check="(30-0.25*4*9.8)/4")
Q("pm_206", 2, "hard", f"A 2 kg object falls with air drag F = −bv, b = 4 kg/s. What is its terminal speed? {G}", ["4.9 m/s", "19.6 m/s", "0.5 m/s", "9.8 m/s"], "A",
  "At terminal speed drag balances weight: bv = mg, v = (2)(9.8)/4 = 4.9 m/s.",
  {"B": "That's mg itself. Divide by b.", "C": "That's m/b.", "D": "That's g. Use v = mg/b."},
  check="2*9.8/4")
Q("pm_207", 2, "easy", "A book rests on a table. By Newton's third law, what is the partner of Earth's gravitational pull on the book?",
  ["The book's gravitational pull on Earth", "The table's normal force on the book", "The book's push on the table", "Friction on the book"], "A",
  "Third-law pairs are the same type of force acting on two different objects: Earth pulls the book, the book pulls Earth.",
  {"B": "It's equal and opposite here, but it acts on the same object (the book) and is a different kind of force.",
   "C": "That's the partner of the normal force, not of gravity.", "D": "No friction acts on a resting book with no sideways push."})

# ---------- Unit 3: Work, Energy, and Power ----------
Q("pm_301", 3, "easy", "A 10 N force at 60° to the motion pulls a box 5 m. How much work does it do?", ["25 J", "50 J", "43.3 J", "2 J"], "A",
  "W = Fd cos θ = 10(5)(0.5) = 25 J.",
  {"B": "Only the component along the motion does work: multiply by cos 60°.", "C": "That uses sin 60°; work uses cos θ.",
   "D": "Multiply F and d, don't divide."},
  check="10*5*cos(pi/3)")
Q("pm_302", 3, "medium", "A spring with k = 200 N/m is compressed 0.1 m. How much energy does it store?", ["1 J", "2 J", "20 J", "10 J"], "A",
  "U = ½kx² = ½(200)(0.01) = 1 J.",
  {"B": "Don't forget the ½.", "C": "20 N is the spring force kx, not the energy.",
   "D": "Square the compression: x² = 0.01."},
  check="Rational(1, 2)*200*Rational(1, 10)**2")
Q("pm_303", 3, "medium", f"A block slides from rest down a frictionless slope, dropping 5 m. How fast is it going at the bottom? {G}",
  ["9.9 m/s", "98 m/s", "7 m/s", "49 m/s"], "A",
  "mgh = ½mv², so v = √(2gh) = √(98) = 9.9 m/s.",
  {"B": "Take the square root of 2gh.", "C": "That's √(gh). Keep the 2: v = √(2gh).",
   "D": "That's gh. Use v = √(2gh)."},
  check="sqrt(2*9.8*5)")
Q("pm_304", 3, "medium", f"A motor lifts 50 kg up 4 m in 2 s at constant speed. What is its power output? {G}", ["980 W", "1960 W", "400 W", "100 W"], "A",
  "P = mgh/t = (50)(9.8)(4)/2 = 980 W.",
  {"B": "Divide the work by the time, 2 s.", "C": "That forgets g in the work, mgh.",
   "D": "That's mh/t without g."},
  check="50*9.8*4/2")
Q("pm_305", 3, "hard", "A force F(x) = 3x² N acts from x = 0 to x = 2 m. How much work does it do?", ["8 J", "12 J", "24 J", "6 J"], "A",
  "W = ∫₀² 3x² dx = x³ from 0 to 2 = 8 J.",
  {"B": "12 N is the force at x = 2. Work is the integral.", "C": "That's F(2) × 2 m, which assumes a constant force.",
   "D": "∫3x² dx = x³, evaluated at 2 gives 8."},
  check="integrate(3*x**2, (x, 0, 2))")
Q("pm_306", 3, "hard", "A particle has potential energy U(x) = 4x² − x⁴ (joules, meters). What force acts on it at x = 1 m?", ["−4 N", "4 N", "3 N", "−8 N"], "A",
  "F = −dU/dx = −(8x − 4x³) = −(8 − 4) = −4 N.",
  {"B": "F = −dU/dx: keep the minus sign.", "C": "3 J is U(1), not the force.",
   "D": "Include the −4x³ term: 8 − 4 = 4, so F = −4 N."},
  check="-diff(4*x**2-x**4, x).subs(x, 1)")
Q("pm_307", 3, "medium", "A 2 kg ball speeds up from 3 m/s to 5 m/s. How much net work was done on it?", ["16 J", "4 J", "64 J", "34 J"], "A",
  "W = ΔKE = ½(2)(5²) − ½(2)(3²) = 25 − 9 = 16 J.",
  {"B": "That uses the change in speed, 2 m/s, squared. Square each speed first.",
   "C": "Don't forget the ½ and the subtraction.", "D": "Subtract the initial kinetic energy, don't add it."},
  check="Rational(1, 2)*2*(5**2-3**2)")

# ---------- Unit 4: Systems of Particles and Linear Momentum ----------
Q("pm_401", 4, "easy", "What is the momentum of a 3 kg object moving at 4 m/s?", ["12 kg·m/s", "24 kg·m/s", "0.75 kg·m/s", "7 kg·m/s"], "A",
  "p = mv = 3 × 4 = 12 kg·m/s.",
  {"B": "That's mv², twice the kinetic energy.", "C": "That's m/v.", "D": "Multiply, don't add."},
  check="3*4")
Q("pm_402", 4, "medium", "A 2 kg cart at 6 m/s hits a 4 kg cart at rest and they stick. How fast do they move together?", ["2 m/s", "3 m/s", "6 m/s", "4 m/s"], "A",
  "Momentum is conserved: 2(6) = 6v, so v = 2 m/s.",
  {"B": "Divide by the total mass, 6 kg, not 4 kg.", "C": "The stuck pair is heavier, so it moves slower.",
   "D": "12 kg·m/s ÷ 6 kg = 2 m/s."},
  check="2*6/(2+4)")
Q("pm_403", 4, "medium", "A force F(t) = 6t N acts from t = 0 to t = 2 s. What impulse does it deliver?", ["12 N·s", "6 N·s", "24 N·s", "3 N·s"], "A",
  "J = ∫F dt = ∫₀² 6t dt = 3t² from 0 to 2 = 12 N·s.",
  {"B": "Integrate 6t to 3t², then evaluate at 2.", "C": "That's F(2) × 2 s, which assumes a constant force.",
   "D": "3t² at t = 2 is 12."},
  check="integrate(6*t, (t, 0, 2))")
Q("pm_404", 4, "medium", "A 2 kg mass sits at x = 0 and a 6 kg mass at x = 4 m. Where is the center of mass?", ["3 m", "2 m", "1 m", "4 m"], "A",
  "x_cm = (2·0 + 6·4)/(2 + 6) = 24/8 = 3 m.",
  {"B": "The midpoint ignores the masses. It shifts toward the heavier one.", "C": "That puts the weights on the wrong ends.",
   "D": "It's pulled toward the 6 kg mass but not all the way."},
  check="(2*0+6*4)/(2+6)")
Q("pm_405", 4, "hard", "A ball moving at v hits an identical ball at rest in a head-on elastic collision. What happens?",
  ["The first ball stops; the second moves at v", "Both move at v/2", "The first bounces back at v", "Both stop"], "A",
  "Equal masses in a head-on elastic collision swap velocities: that conserves both momentum and kinetic energy.",
  {"B": "That conserves momentum but loses half the kinetic energy (that's a perfectly inelastic result).",
   "C": "Then momentum would go from mv to −mv + (something), and energy wouldn't balance.",
   "D": "Momentum mv can't disappear."})
Q("pm_406", 4, "hard", "A 2 m rod has linear density λ = 3x kg/m (x from one end). Where is its center of mass?", ["4/3 m", "1 m", "2/3 m", "3/2 m"], "A",
  "x_cm = ∫xλ dx / ∫λ dx = ∫₀² 3x² dx / ∫₀² 3x dx = 8/6 = 4/3 m.",
  {"B": "1 m is the middle, true only for a uniform rod. Here it's heavier toward x = 2.",
   "C": "That's measured from the wrong end.", "D": "∫3x² dx = 8 and ∫3x dx = 6, so 8/6."},
  check="integrate(3*x**2, (x, 0, 2))/integrate(3*x, (x, 0, 2))")
Q("pm_407", 4, "medium", "A 5 kg object at rest explodes into 2 kg moving right at 6 m/s and a 3 kg piece. What is the 3 kg piece's velocity?",
  ["4 m/s left", "4 m/s right", "6 m/s left", "2.4 m/s left"], "A",
  "Total momentum stays 0: 2(6) + 3v = 0, so v = −4 m/s (left).",
  {"B": "The pieces must move in opposite directions to keep the total momentum zero.",
   "C": "The heavier piece moves slower: 12/3 = 4 m/s.", "D": "Divide 12 kg·m/s by the 3 kg piece, not by 5 kg."})

# ---------- Unit 5: Rotation ----------
Q("pm_501", 5, "easy", "A 20 N force is applied perpendicular to a wrench 0.5 m from the bolt. What is the torque?", ["10 N·m", "40 N·m", "20 N·m", "0.025 N·m"], "A",
  "τ = rF = 0.5 × 20 = 10 N·m.",
  {"B": "That's F/r. Torque is r × F.", "C": "Multiply by the lever arm, 0.5 m.", "D": "That's r/F."},
  check="Rational(1, 2)*20")
Q("pm_502", 5, "medium", "A wheel starts from rest with angular acceleration 2 rad/s². What is its angular speed after 5 s?", ["10 rad/s", "25 rad/s", "2.5 rad/s", "50 rad/s"], "A",
  "ω = αt = 2 × 5 = 10 rad/s.",
  {"B": "25 rad is the angle turned, ½αt².", "C": "Multiply α by t.", "D": "That's αt²."},
  check="2*5")
Q("pm_503", 5, "medium", "What is the moment of inertia of a uniform 3 kg rod, 2 m long, about one end? (I = (1/3)ML²)", ["4 kg·m²", "1 kg·m²", "12 kg·m²", "6 kg·m²"], "A",
  "I = (1/3)(3)(2²) = 4 kg·m².",
  {"B": "That's (1/12)ML², the value about the center.", "C": "That's ML², as if all the mass were at the end.",
   "D": "Use 1/3, not 1/2."},
  check="Rational(1, 3)*3*2**2")
Q("pm_504", 5, "hard", f"A solid disk rolls without slipping from rest down a ramp, dropping 3 m. How fast is it going at the bottom? {G}",
  ["6.26 m/s", "7.67 m/s", "5.42 m/s", "8.85 m/s"], "A",
  "mgh = ½mv² + ½(½mr²)(v/r)² = ¾mv². So v = √(4gh/3) = √(39.2) = 6.26 m/s.",
  {"B": "That's √(2gh), for sliding without friction. Rolling stores some energy as spin.",
   "C": "That's √(gh), the answer for a hoop (I = mr²), not a solid disk.",
   "D": "Rolling objects end up slower than √(2gh), not faster."},
  check="sqrt(4*9.8*3/3)")
Q("pm_505", 5, "medium", "A spinning skater pulls in her arms, halving her moment of inertia. What happens to her angular speed?",
  ["It doubles", "It halves", "It stays the same", "It quadruples"], "A",
  "No outside torque, so L = Iω is conserved. Halve I and ω doubles.",
  {"B": "I and ω trade off: smaller I means faster spin.", "C": "Angular momentum is conserved, not angular speed.",
   "D": "L = Iω: halving I doubles ω, it doesn't quadruple it."})
Q("pm_506", 5, "hard", "A solid disk (m = 4 kg, r = 0.5 m) spins at 10 rad/s. What is its rotational kinetic energy?", ["25 J", "50 J", "100 J", "12.5 J"], "A",
  "I = ½mr² = ½(4)(0.25) = 0.5 kg·m². KE = ½Iω² = ½(0.5)(100) = 25 J.",
  {"B": "That uses I = mr², a hoop.", "C": "That drops both halves.", "D": "Square ω: ω² = 100."},
  check="Rational(1, 2)*(Rational(1, 2)*4*Rational(1, 4))*10**2")
Q("pm_507", 5, "medium", "A uniform 2 kg rod 3 m long rotates about an axis 0.5 m from its center. What is its moment of inertia?", ["2 kg·m²", "1.5 kg·m²", "6 kg·m²", "2.5 kg·m²"], "A",
  "Parallel axis: I = (1/12)ML² + Md² = (1/12)(2)(9) + 2(0.25) = 1.5 + 0.5 = 2 kg·m².",
  {"B": "That's the center value. Add Md² for the shifted axis.", "C": "That's (1/3)ML², about an end.",
   "D": "d² = 0.25, so Md² = 0.5, not 1."},
  check="Rational(1, 12)*2*9+2*Rational(1, 4)")

# ---------- Unit 6: Oscillations ----------
Q("pm_601", 6, "easy", "A 0.5 kg mass on a spring with k = 50 N/m oscillates. What is the period?", ["0.628 s", "0.1 s", "6.28 s", "0.0628 s"], "A",
  "T = 2π√(m/k) = 2π√(0.01) = 0.2π ≈ 0.628 s.",
  {"B": "That's √(m/k). Multiply by 2π.", "C": "√0.01 = 0.1, so T = 0.628, not 6.28.", "D": "Take the square root of m/k."},
  check="2*pi*sqrt(0.5/50)")
Q("pm_602", 6, "medium", f"What is the period of a simple pendulum 2.45 m long? {G}", ["3.14 s", "1.57 s", "6.28 s", "0.5 s"], "A",
  "T = 2π√(L/g) = 2π√(0.25) = 2π(0.5) = π ≈ 3.14 s.",
  {"B": "Multiply by 2π, not π.", "C": "√0.25 = 0.5.", "D": "0.5 s is √(L/g). Multiply by 2π."},
  check="2*pi*sqrt(2.45/9.8)")
Q("pm_603", 6, "medium", "An oscillator follows x(t) = 0.2cos(5t) (meters, seconds). What is its maximum speed?", ["1 m/s", "0.2 m/s", "5 m/s", "25 m/s"], "A",
  "v = −0.2(5)sin(5t), so v_max = Aω = 0.2 × 5 = 1 m/s.",
  {"B": "0.2 m is the amplitude.", "C": "5 rad/s is ω. Multiply by A.", "D": "That's ω²."},
  check="Rational(1, 5)*5")
Q("pm_604", 6, "medium", "For x(t) = 0.2cos(5t), what is the maximum acceleration?", ["5 m/s²", "1 m/s²", "25 m/s²", "0.2 m/s²"], "A",
  "a_max = Aω² = 0.2 × 25 = 5 m/s².",
  {"B": "That's Aω, the maximum speed.", "C": "Multiply ω² by the amplitude 0.2.", "D": "That's the amplitude."},
  check="Rational(1, 5)*5**2")
Q("pm_605", 6, "hard", "A 1 kg mass on a spring (k = 100 N/m) oscillates with amplitude 0.1 m. How fast is it moving at x = 0.05 m?", ["0.866 m/s", "1 m/s", "0.5 m/s", "0.75 m/s"], "A",
  "½mv² = ½k(A² − x²): v = √(100(0.01 − 0.0025)/1) = √0.75 = 0.866 m/s.",
  {"B": "1 m/s is the maximum speed, at x = 0.", "C": "Speed doesn't scale linearly with position. Use energy.",
   "D": "0.75 is v². Take the square root."},
  check="sqrt(100*(0.01-0.0025)/1)")
Q("pm_606", 6, "medium", "The mass on a spring is doubled. What happens to the period?", ["It is multiplied by √2", "It doubles", "It halves", "It is unchanged"], "A",
  "T = 2π√(m/k), so doubling m multiplies T by √2.",
  {"B": "T depends on √m, not m.", "C": "More mass means slower oscillation, a longer period.",
   "D": "That's true for a pendulum's mass, not a spring's."})
Q("pm_607", 6, "hard", f"A uniform rod 1.5 m long swings from one end as a physical pendulum. What is its period? (I = (1/3)ML²) {G}",
  ["2.01 s", "2.46 s", "1.74 s", "3.48 s"], "A",
  "T = 2π√(I/(mgd)) with d = L/2: T = 2π√((1/3)L²/(g·L/2)) = 2π√(2L/(3g)) = 2.01 s.",
  {"B": "That treats it as a simple pendulum of length 1.5 m.", "C": "That treats it as a point mass at the center (length 0.75 m).",
   "D": "That uses I = ML², as if all the mass were at the far end."},
  check="2*pi*sqrt(2*1.5/(3*9.8))")
