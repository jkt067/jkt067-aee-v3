"""AP Physics C: E&M questions. k = 9 × 10⁹ N·m²/C², μ₀ = 4π × 10⁻⁷ T·m/A, ε₀ = 8.85 × 10⁻¹² F/m."""
SUBJECT = "ap_physics_c_em"
QUESTIONS = []


def Q(id, unit, difficulty, prompt, choices, answer, explanation, why_wrong, check=None, antideriv=False):
    QUESTIONS.append(dict(id=id, unit=unit, difficulty=difficulty, prompt=prompt, choices=choices, answer=answer,
                          explanation=explanation, why_wrong=why_wrong, check=check, antideriv=antideriv))


K = "Use k = 9 × 10⁹ N·m²/C²."

# ---------- Unit 1: Electrostatics ----------
Q("pe_101", 1, "easy", f"What is the force between a 2 μC charge and a 3 μC charge 0.3 m apart? {K}", ["0.6 N", "0.18 N", "6 N", "1.8 N"], "A",
  "F = kq₁q₂/r² = (9 × 10⁹)(6 × 10⁻¹²)/0.09 = 0.6 N.",
  {"B": "Square the distance: r² = 0.09, not 0.3.", "C": "Check the powers of ten: μC is 10⁻⁶ C.",
   "D": "Recheck the division: kq₁q₂ = 0.054, and 0.054 ÷ 0.09 = 0.6."},
  check="9e9*2e-6*3e-6/0.3**2")
Q("pe_102", 1, "medium", f"What is the electric field 2 m from a 4 μC point charge? {K}", ["9000 N/C", "18000 N/C", "4500 N/C", "36000 N/C"], "A",
  "E = kq/r² = (9 × 10⁹)(4 × 10⁻⁶)/4 = 9000 N/C.",
  {"B": "That divides by r = 2. Use r² = 4.", "C": "Field doesn't have a ½ in it.", "D": "That forgets to divide by r² at all."},
  check="9e9*4e-6/2**2")
Q("pe_103", 1, "medium", f"What is the electric potential 3 m from a 6 nC point charge? {K}", ["18 V", "6 V", "54 V", "2 V"], "A",
  "V = kq/r = (9 × 10⁹)(6 × 10⁻⁹)/3 = 18 V.",
  {"B": "That divides by r² = 9. Potential uses r, not r².", "C": "Divide by r = 3.", "D": "That's 6/3, leaving out k and the 10⁻⁹. kq = 54 V·m, and 54/3 = 18."},
  check="9e9*6e-9/3")
Q("pe_104", 1, "medium", "Inside a uniformly charged solid insulating sphere, how does the field depend on distance r from the center?",
  ["E grows in proportion to r", "E is zero", "E falls off as 1/r²", "E is constant"], "A",
  "Gauss's law: the charge enclosed grows like r³ and the surface area like r², so E ∝ r³/r² = r.",
  {"B": "E = 0 inside a conductor. An insulator holds charge throughout its volume.",
   "C": "1/r² is the field outside the sphere.", "D": "The enclosed charge changes with r, so E does too."})
Q("pe_105", 1, "hard", "How much work does it take to move a 2 μC charge from a point at 100 V to a point at 300 V?",
  ["4 × 10⁻⁴ J", "2 × 10⁻⁴ J", "6 × 10⁻⁴ J", "8 × 10⁻⁴ J"], "A",
  "W = qΔV = (2 × 10⁻⁶)(200) = 4 × 10⁻⁴ J.",
  {"B": "That uses 100 V. Use the difference, 300 − 100 = 200 V.", "C": "That uses 300 V. Use the difference.",
   "D": "That adds the potentials. Use the difference."},
  check="2e-6*(300-100)")
Q("pe_106", 1, "hard", f"What is the field 0.5 m from a long line of charge with λ = 2 μC/m? {K}",
  ["7.2 × 10⁴ N/C", "3.6 × 10⁴ N/C", "1.44 × 10⁵ N/C", "1.8 × 10⁴ N/C"], "A",
  "Gauss's law gives E = 2kλ/r = 2(9 × 10⁹)(2 × 10⁻⁶)/0.5 = 7.2 × 10⁴ N/C.",
  {"B": "For a line, E = 2kλ/r. That drops the 2.", "C": "That divides by r² = 0.25. A line's field falls off as 1/r, so divide by r = 0.5.",
   "D": "That leaves out r. E = 2kλ/r."},
  check="2*9e9*2e-6/0.5")
Q("pe_107", 1, "medium", "The potential along x is V(x) = 5x² volts. What is the electric field at x = 2 m?", ["−20 V/m", "20 V/m", "−10 V/m", "10 V/m"], "A",
  "E = −dV/dx = −10x = −20 V/m at x = 2.",
  {"B": "E = −dV/dx: keep the minus sign.", "C": "dV/dx = 10x = 20 at x = 2.", "D": "Both the sign and the factor of x are off."},
  check="-diff(5*x**2, x).subs(x, 2)")

# ---------- Unit 2: Conductors, Capacitors, Dielectrics ----------
Q("pe_201", 2, "easy", "A 4 μF capacitor is connected to 10 V. How much charge does it hold?", ["40 μC", "2.5 μC", "0.4 μC", "400 μC"], "A",
  "Q = CV = 4 μF × 10 V = 40 μC.",
  {"B": "That's V/C. Q = CV.", "C": "That's C/V.", "D": "4 × 10 = 40, not 400."},
  check="4*10")
Q("pe_202", 2, "medium", "How much energy is stored in a 2 μF capacitor at 100 V?", ["0.01 J", "0.02 J", "100 J", "0.0002 J"], "A",
  "U = ½CV² = ½(2 × 10⁻⁶)(10⁴) = 0.01 J.",
  {"B": "Don't forget the ½.", "C": "Convert μF to F: 2 × 10⁻⁶.", "D": "Square the voltage: 100² = 10⁴."},
  check="Rational(1, 2)*2e-6*100**2")
Q("pe_203", 2, "medium", "What is the equivalent capacitance of 3 μF and 6 μF in series?", ["2 μF", "9 μF", "4.5 μF", "18 μF"], "A",
  "Series capacitors: 1/C = 1/3 + 1/6 = 1/2, so C = 2 μF.",
  {"B": "Capacitors add directly in parallel, not series.", "C": "That's their average.", "D": "That's their product."},
  check="1/(Rational(1, 3)+Rational(1, 6))")
Q("pe_204", 2, "medium", "A capacitor stays connected to a battery while a dielectric with κ = 3 is slid in. What happens to its charge?",
  ["It triples", "It drops to one third", "It stays the same", "It goes to zero"], "A",
  "C becomes κC = 3C. The battery holds V fixed, so Q = CV triples.",
  {"B": "That would happen to V if the capacitor were disconnected. Here V is fixed.",
   "C": "Charge stays the same only if the capacitor is disconnected.", "D": "The battery keeps it charged."})
Q("pe_205", 2, "hard", "A parallel-plate capacitor has plates of area 0.02 m² that are 1 mm apart. What is its capacitance? (ε₀ = 8.85 × 10⁻¹² F/m)",
  ["1.77 × 10⁻¹⁰ F", "1.77 × 10⁻¹³ F", "8.85 × 10⁻¹² F", "4.43 × 10⁻¹¹ F"], "A",
  "C = ε₀A/d = (8.85 × 10⁻¹²)(0.02)/(10⁻³) = 1.77 × 10⁻¹⁰ F.",
  {"B": "Convert 1 mm to 10⁻³ m and divide by it.", "C": "That's ε₀ alone. Multiply by A/d = 20.",
   "D": "That divides by 4 somewhere. C = ε₀A/d."},
  check="8.85e-12*0.02/1e-3")
Q("pe_206", 2, "medium", "What is the electric field inside a solid conductor in electrostatic equilibrium?",
  ["Zero", "The same as just outside it", "Largest at the center", "It points toward the surface"], "A",
  "If there were a field inside, free charges would move. In equilibrium they've stopped, so E = 0 inside.",
  {"B": "Charges rearrange on the surface to cancel the field inside.", "C": "The field is zero everywhere inside.",
   "D": "Any field inside would push the free charges until it vanished."})
Q("pe_207", 2, "hard", f"A conducting sphere of radius 0.1 m carries 1 nC. What is the potential at its center? {K}", ["90 V", "0 V", "900 V", "9 V"], "A",
  "Inside a conductor E = 0, so V is constant and equal to the surface value kQ/R = (9 × 10⁹)(10⁻⁹)/0.1 = 90 V.",
  {"B": "The field is zero inside, not the potential.", "C": "That divides by R² = 0.01. Potential uses R.",
   "D": "Divide by 0.1, which multiplies by 10."},
  check="9e9*1e-9/0.1")

# ---------- Unit 3: Electric Circuits ----------
Q("pe_301", 3, "easy", "What current flows through a 4 Ω resistor connected to 12 V?", ["3 A", "48 A", "0.33 A", "8 A"], "A",
  "I = V/R = 12/4 = 3 A.", {"B": "That's V × R.", "C": "That's R/V.", "D": "Divide, don't subtract."}, check="12/4")
Q("pe_302", 3, "medium", "What is the equivalent resistance of 6 Ω and 3 Ω in parallel?", ["2 Ω", "9 Ω", "4.5 Ω", "18 Ω"], "A",
  "1/R = 1/6 + 1/3 = 1/2, so R = 2 Ω. (Parallel is always less than the smallest.)",
  {"B": "Resistors add directly in series, not parallel.", "C": "That's the average.", "D": "That's the product."},
  check="1/(Rational(1, 6)+Rational(1, 3))")
Q("pe_303", 3, "medium", "A 2 A current flows through a 5 Ω resistor. What power does it dissipate?", ["20 W", "10 W", "100 W", "2.5 W"], "A",
  "P = I²R = 4 × 5 = 20 W.",
  {"B": "10 V is the voltage IR. Power is I²R.", "C": "That's (IR)², which is V². Divide by R: V²/R = 20 W.", "D": "That's R/I."},
  check="2**2*5")
Q("pe_304", 3, "hard", "What is the time constant of a 2 kΩ resistor in series with a 5 μF capacitor?", ["0.01 s", "10 s", "1 × 10⁻⁵ s", "400 s"], "A",
  "τ = RC = (2000)(5 × 10⁻⁶) = 0.01 s.",
  {"B": "Convert μF: 5 × 10⁻⁶ F.", "C": "That uses 2 Ω. 2 kΩ is 2000 Ω.", "D": "That's R/C."},
  check="2000*5e-6")
Q("pe_305", 3, "hard", "An uncharged capacitor charges through a resistor. After one time constant, what fraction of its final charge does it have?",
  ["About 63%", "About 37%", "50%", "100%"], "A",
  "Q = Q₀(1 − e^(−t/τ)). At t = τ: 1 − 1/e ≈ 0.63.",
  {"B": "37% (1/e) is what's left to go, or the remaining charge when discharging.",
   "C": "Half charge happens at t = τ ln 2 ≈ 0.69τ.", "D": "It only approaches full charge; it never quite reaches it."})
Q("pe_306", 3, "medium", "A 9 V battery with 1 Ω internal resistance drives a 2 Ω resistor. What is the battery's terminal voltage?", ["6 V", "9 V", "3 V", "4.5 V"], "A",
  "I = 9/(1 + 2) = 3 A. Terminal voltage = 9 − (3)(1) = 6 V.",
  {"B": "9 V is the emf. Some voltage is lost inside the battery.", "C": "3 V is the drop inside the battery.",
   "D": "Split 9 V in proportion to resistance: 2 Ω gets 2/3 of it."},
  check="9-(9/(1+2))*1")
Q("pe_307", 3, "medium", "Resistors of 2 Ω and 4 Ω are in series across 12 V. What is the voltage across the 4 Ω resistor?", ["8 V", "4 V", "6 V", "12 V"], "A",
  "I = 12/6 = 2 A. V = IR = 2 × 4 = 8 V.",
  {"B": "That's the voltage across the 2 Ω resistor.", "C": "Voltage divides in proportion to resistance, not equally.",
   "D": "12 V is across both together."},
  check="12*4/(2+4)")

# ---------- Unit 4: Magnetic Fields ----------
Q("pe_401", 4, "easy", "A 2 C charge moves at 3 m/s perpendicular to a 0.5 T field. What magnetic force acts on it?", ["3 N", "12 N", "0.33 N", "6 N"], "A",
  "F = qvB = 2 × 3 × 0.5 = 3 N.", {"B": "That divides by B instead of multiplying.", "C": "Multiply all three.", "D": "Include B = 0.5."},
  check="2*3*Rational(1, 2)")
Q("pe_402", 4, "medium", "What is the magnetic field 0.1 m from a long straight wire carrying 5 A? (μ₀ = 4π × 10⁻⁷ T·m/A)",
  ["1 × 10⁻⁵ T", "2 × 10⁻⁵ T", "5 × 10⁻⁶ T", "6.28 × 10⁻⁵ T"], "A",
  "B = μ₀I/(2πr) = (4π × 10⁻⁷)(5)/(2π × 0.1) = 10⁻⁵ T.",
  {"B": "That drops the 2 in 2πr.", "C": "That doubles the distance. Use r = 0.1 m.", "D": "That forgets to divide by 2π."},
  check="4*pi*1e-7*5/(2*pi*0.1)")
Q("pe_403", 4, "medium",
  "A proton (m = 1.67 × 10⁻²⁷ kg, q = 1.6 × 10⁻¹⁹ C) moves at 10⁶ m/s perpendicular to a 0.1 T field. What is the radius of its path?",
  ["0.104 m", "1.04 m", "0.0104 m", "9.6 m"], "A",
  "qvB = mv²/r, so r = mv/(qB) = (1.67 × 10⁻²¹)/(1.6 × 10⁻²⁰) = 0.104 m.",
  {"B": "Check the powers of ten in qB = 1.6 × 10⁻²⁰.", "C": "That's off by a factor of 10. Recheck qB.",
   "D": "That's qB/(mv), upside down."},
  check="1.67e-27*1e6/(1.6e-19*0.1)")
Q("pe_404", 4, "medium", "A 0.5 m wire carries 4 A perpendicular to a 0.2 T field. What force acts on it?", ["0.4 N", "10 N", "1.6 N", "0.1 N"], "A",
  "F = ILB = 4 × 0.5 × 0.2 = 0.4 N.", {"B": "That divides by B.", "C": "Include B = 0.2.", "D": "That leaves out the current, 4 A."},
  check="4*Rational(1, 2)*Rational(1, 5)")
Q("pe_405", 4, "hard", "A long solenoid has 1000 turns per meter and carries 2 A. What is the field inside? (μ₀ = 4π × 10⁻⁷ T·m/A)",
  ["2.51 × 10⁻³ T", "1.26 × 10⁻³ T", "5.03 × 10⁻³ T", "4 × 10⁻⁷ T"], "A",
  "B = μ₀nI = (4π × 10⁻⁷)(1000)(2) = 2.51 × 10⁻³ T.",
  {"B": "That forgets the current of 2 A.", "C": "That counts the current twice.", "D": "Multiply by n and I."},
  check="4*pi*1e-7*1000*2")
Q("pe_406", 4, "medium", "A charged particle moves through a uniform magnetic field. What does the magnetic force do to its speed?",
  ["Nothing; only its direction changes", "It increases", "It decreases", "It depends on the sign of the charge"], "A",
  "The magnetic force is always perpendicular to the velocity, so it does no work and the speed stays constant.",
  {"B": "A perpendicular force can't add kinetic energy.", "C": "A perpendicular force can't remove kinetic energy.",
   "D": "The sign changes which way it curves, not its speed."})
Q("pe_407", 4, "hard", "Two parallel wires 1 m long and 0.2 m apart carry 10 A and 5 A in the same direction. What is the force between them? (μ₀ = 4π × 10⁻⁷ T·m/A)",
  ["5 × 10⁻⁵ N, attractive", "5 × 10⁻⁵ N, repulsive", "2.5 × 10⁻⁵ N, attractive", "1 × 10⁻⁴ N, attractive"], "A",
  "F = μ₀I₁I₂L/(2πd) = (2 × 10⁻⁷)(50)(1)/0.2 = 5 × 10⁻⁵ N. Currents in the same direction attract.",
  {"B": "Parallel currents in the same direction attract.", "C": "That's half the answer. μ₀/(2π) = 2 × 10⁻⁷, so F = (2 × 10⁻⁷)(50)/0.2.",
   "D": "That uses d = 0.1 m. The wires are 0.2 m apart."})

# ---------- Unit 5: Electromagnetism ----------
Q("pe_501", 5, "easy", "The flux through a loop drops from 0.6 Wb to 0.2 Wb in 0.1 s. What is the average induced emf?", ["4 V", "0.04 V", "8 V", "2 V"], "A",
  "|emf| = ΔΦ/Δt = 0.4/0.1 = 4 V.", {"B": "Divide by Δt, don't multiply.", "C": "That uses 0.8 Wb. The change is 0.4 Wb.",
   "D": "That uses 0.2 Wb, the final flux, not the change."},
  check="(0.6-0.2)/0.1")
Q("pe_502", 5, "medium", "A 50-turn coil of area 0.02 m² sits in a field that rises from 0 to 0.5 T in 0.2 s. What is the average emf?", ["2.5 V", "0.05 V", "125 V", "0.5 V"], "A",
  "emf = NAΔB/Δt = 50(0.02)(0.5)/0.2 = 2.5 V.",
  {"B": "That's for one turn. Multiply by N = 50.", "C": "That leaves out the area, 0.02 m².",
   "D": "Divide by the time, 0.2 s."},
  check="50*0.02*0.5/0.2")
Q("pe_503", 5, "medium", "A 0.5 m rod moves at 4 m/s perpendicular to a 0.3 T field. What emf is induced across it?", ["0.6 V", "6.67 V", "2 V", "0.15 V"], "A",
  "Motional emf = BLv = 0.3 × 0.5 × 4 = 0.6 V.", {"B": "That divides by B.", "C": "Include B = 0.3.", "D": "Include v = 4 m/s."},
  check="0.3*0.5*4")
Q("pe_504", 5, "medium", "The north pole of a magnet is pushed toward a loop. What does the induced current do?",
  ["Makes a north pole facing the magnet, pushing it away", "Makes a south pole facing the magnet, pulling it in",
   "Nothing, because the magnet isn't touching the loop", "Flows only while the magnet sits still"], "A",
  "Lenz's law: the induced current opposes the change in flux. Rising flux from a north pole is opposed by a north pole facing it.",
  {"B": "That would increase the flux further and add energy for free.", "C": "Induction needs a changing flux, not contact.",
   "D": "A still magnet gives no change in flux, so no current."})
Q("pe_505", 5, "hard", "The current through a 0.2 H inductor changes at 3 A/s. What emf does the inductor produce?", ["0.6 V", "15 V", "0.067 V", "6 V"], "A",
  "|emf| = L·dI/dt = 0.2 × 3 = 0.6 V.", {"B": "That's (dI/dt)/L.", "C": "That's L/(dI/dt).", "D": "0.2 × 3 = 0.6."},
  check="0.2*3")
Q("pe_506", 5, "hard", "How much energy is stored in a 0.4 H inductor carrying 5 A?", ["5 J", "10 J", "1 J", "2 J"], "A",
  "U = ½LI² = ½(0.4)(25) = 5 J.", {"B": "Don't forget the ½.", "C": "Square the current: 25.", "D": "That's LI, not ½LI²."},
  check="Rational(1, 2)*0.4*5**2")
Q("pe_507", 5, "hard", "What is the time constant of an RL circuit with L = 0.3 H and R = 6 Ω?", ["0.05 s", "1.8 s", "20 s", "0.5 s"], "A",
  "τ = L/R = 0.3/6 = 0.05 s.", {"B": "That's LR. τ = L/R.", "C": "That's R/L.", "D": "0.3/6 = 0.05."},
  check="0.3/6")
