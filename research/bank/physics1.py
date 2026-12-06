"""AP Physics 1 (2024 course units). g = 9.8 m/s²."""
from _q import maker

SUBJECT = "ap_physics_1"
UNITS = {1: "Kinematics", 2: "Force and Translational Dynamics", 3: "Work, Energy, and Power", 4: "Linear Momentum",
         5: "Torque and Rotational Dynamics", 6: "Energy and Momentum of Rotating Systems", 7: "Oscillations", 8: "Fluids"}
QUESTIONS = []
Q = maker(QUESTIONS)
G = "Use g = 9.8 m/s²."

Q("p1_101", 1, "easy", "A runner covers 120 m in 8 s. What is her average speed?", ["15 m/s", "960 m/s", "0.067 m/s", "128 m/s"], "A",
  "Average speed = distance/time = 120/8 = 15 m/s.", {"B": "Divide, don't multiply.", "C": "That's time/distance.", "D": "That adds them."},
  check="120/8")
Q("p1_102", 1, "medium", "A car speeds up from 5 m/s to 25 m/s in 4 s. What is its acceleration?", ["5 m/s²", "6.25 m/s²", "7.5 m/s²", "20 m/s²"], "A",
  "a = Δv/Δt = 20/4 = 5 m/s².", {"B": "That's 25/4. Use the change in speed, 20.", "C": "That's 30/4. Subtract the speeds.",
  "D": "20 m/s is the change in speed. Divide by 4 s."},
  check="(25-5)/4")
Q("p1_103", 1, "medium", f"A rock is dropped from rest. How far does it fall in 2 s? {G}", ["19.6 m", "9.8 m", "39.2 m", "4.9 m"], "A",
  "d = ½gt² = ½(9.8)(4) = 19.6 m.", {"B": "Square the time: t² = 4.", "C": "Don't forget the ½.", "D": "That's the distance in the first 1 s."},
  check="Rational(1, 2)*9.8*2**2")
Q("p1_104", 1, "medium", "What does the slope of a position–time graph give?", ["Velocity", "Acceleration", "Displacement", "Distance traveled"], "A",
  "Slope = Δx/Δt, which is velocity.", {"B": "Acceleration is the slope of a velocity–time graph.",
  "C": "Displacement is read off the position axis.", "D": "Distance is a total, not a slope."})
Q("p1_105", 1, "hard", f"A ball is launched at 20 m/s, 30° above level ground. How long is it in the air? {G}", ["2.04 s", "1.02 s", "3.53 s", "4.08 s"], "A",
  "Vertical speed = 20 sin 30° = 10 m/s. Time up = 10/9.8 = 1.02 s; total = 2.04 s.",
  {"B": "That's only the trip up.", "C": "That uses 20 cos 30°, the horizontal part.", "D": "That doubles it twice."},
  check="2*20*sin(pi/6)/9.8")

Q("p1_201", 2, "easy", f"What is the weight of a 50 kg person? {G}", ["490 N", "50 N", "5.1 N", "59.8 N"], "A",
  "W = mg = 50 × 9.8 = 490 N.", {"B": "50 kg is mass. Multiply by g.", "C": "That's m/g.", "D": "Multiply m and g, don't add."},
  check="50*9.8")
Q("p1_202", 2, "medium", "A 12 N push moves a 3 kg box against 3 N of friction. What is its acceleration?", ["3 m/s²", "4 m/s²", "5 m/s²", "1 m/s²"], "A",
  "Net force = 12 − 3 = 9 N. a = 9/3 = 3 m/s².", {"B": "Subtract friction first.", "C": "Friction opposes the push; subtract it.",
  "D": "That's friction/mass."},
  check="(12-3)/3")
Q("p1_203", 2, "medium", "A car drives at a constant 25 m/s on a straight road. What is the net force on it?", ["Zero", "Forward, equal to the engine force",
  "Backward, equal to friction", "It depends on the car's mass"], "A",
  "Constant velocity means zero acceleration, so by Newton's second law the net force is zero.",
  {"B": "The engine force is balanced by drag and friction.", "C": "Friction is balanced by the driving force.",
   "D": "With a = 0, F = ma = 0 for any mass."})
Q("p1_204", 2, "medium", "Two masses are moved twice as far apart. What happens to the gravitational force between them?", ["It becomes 1/4", "It becomes 1/2",
  "It doubles", "It stays the same"], "A",
  "F ∝ 1/r², so doubling r divides the force by 4.", {"B": "Gravity follows an inverse-square law.", "C": "Farther apart means weaker.",
  "D": "The force depends on distance."})
Q("p1_205", 2, "hard", f"A 2 kg mass hangs from a string in an elevator accelerating upward at 1 m/s². What is the tension? {G}", ["21.6 N", "19.6 N", "17.6 N", "2 N"], "A",
  "T − mg = ma, so T = m(g + a) = 2(10.8) = 21.6 N.", {"B": "That's the weight; the string must also accelerate it.",
  "C": "That's for accelerating downward.", "D": "That's only ma."},
  check="2*(9.8+1)")
Q("p1_206", 2, "hard", "A 0.5 kg ball on a 0.8 m string moves in a circle at 4 m/s. What is the centripetal force?", ["10 N", "2.5 N", "1.6 N", "20 N"], "A",
  "F = mv²/r = 0.5(16)/0.8 = 10 N.", {"B": "Square the speed: v² = 16.", "C": "That's m·v·r. Use mv²/r.", "D": "Divide by r = 0.8."},
  check="0.5*4**2/0.8")

Q("p1_301", 3, "easy", "What is the kinetic energy of a 2 kg cart moving at 3 m/s?", ["9 J", "6 J", "18 J", "3 J"], "A",
  "KE = ½mv² = ½(2)(9) = 9 J.", {"B": "That's mv, not ½mv².", "C": "Don't forget the ½.", "D": "Square the speed."},
  check="Rational(1, 2)*2*3**2")
Q("p1_302", 3, "medium", f"How much gravitational potential energy does a 10 kg box gain when lifted 3 m? {G}", ["294 J", "30 J", "98 J", "3.06 J"], "A",
  "ΔU = mgh = 10(9.8)(3) = 294 J.", {"B": "Include g.", "C": "That's mg. Multiply by h.", "D": "Multiply, don't divide."},
  check="10*9.8*3")
Q("p1_303", 3, "medium", "A motor does 600 J of work in 4 s. What is its power?", ["150 W", "2400 W", "0.0067 W", "604 W"], "A",
  "P = W/t = 600/4 = 150 W.", {"B": "Divide, don't multiply.", "C": "That's t/W.", "D": "Divide, don't add."}, check="600/4")
Q("p1_304", 3, "hard", "A 4 kg block sliding at 6 m/s is stopped by friction. How much work does friction do?", ["−72 J", "72 J", "−24 J", "−144 J"], "A",
  "Work by friction = ΔKE = 0 − ½(4)(36) = −72 J.", {"B": "Friction removes energy, so its work is negative.",
  "C": "Square the speed: ½(4)(36).", "D": "Don't forget the ½."},
  check="-Rational(1, 2)*4*6**2")
Q("p1_305", 3, "medium", "A pendulum swings with no friction or air resistance. What stays constant?", ["Total mechanical energy", "Kinetic energy",
  "Potential energy", "Speed"], "A",
  "Only gravity does work, and it's conservative, so KE + PE stays the same while each one changes.",
  {"B": "KE peaks at the bottom and is zero at the ends.", "C": "PE peaks at the ends.", "D": "Speed changes through the swing."})

Q("p1_401", 4, "easy", "A 50 N force acts for 0.2 s. What impulse does it deliver?", ["10 N·s", "250 N·s", "50.2 N·s", "0.004 N·s"], "A",
  "J = FΔt = 50 × 0.2 = 10 N·s.", {"B": "That divides F by t.", "C": "Multiply, don't add.", "D": "That's t/F."}, check="50*0.2")
Q("p1_402", 4, "medium", "A 1 kg ball hits a wall at 4 m/s and bounces straight back at 4 m/s. What is the size of its change in momentum?", ["8 kg·m/s", "0", "4 kg·m/s", "16 kg·m/s"], "A",
  "Δp = m(v_f − v_i) = 1(−4 − 4) = −8 kg·m/s, size 8.", {"B": "Speed is the same, but the direction flips, so momentum changes.",
  "C": "It loses 4 and then gains 4 the other way: 8 total.", "D": "Don't square the speed."},
  check="1*(4-(-4))")
Q("p1_403", 4, "medium", "Two carts collide and stick together. What is conserved (no outside forces)?", ["Momentum, but not kinetic energy",
  "Kinetic energy, but not momentum", "Both", "Neither"], "A",
  "Momentum is always conserved without outside forces. Sticking together turns some KE into heat and deformation.",
  {"B": "It's the other way around.", "C": "KE is conserved only in elastic collisions.", "D": "Momentum is conserved."})
Q("p1_404", 4, "hard", "A 3 kg cart at 4 m/s hits a 1 kg cart at rest and they stick. How much kinetic energy is lost?", ["6 J", "24 J", "18 J", "0 J"], "A",
  "v = 12/4 = 3 m/s. KE before = ½(3)(16) = 24 J; after = ½(4)(9) = 18 J. Lost: 6 J.",
  {"B": "That's the KE before.", "C": "That's the KE after.", "D": "Sticking collisions always lose KE."},
  check="Rational(1, 2)*3*16-Rational(1, 2)*4*9")
Q("p1_405", 4, "medium", "Two skaters push off each other from rest. What happens to the velocity of their center of mass?", ["It stays zero",
  "It moves toward the heavier skater", "It moves toward the lighter skater", "It depends on how hard they push"], "A",
  "No outside net force, so the center of mass keeps its velocity, zero.",
  {"B": "Internal forces can't move the center of mass.", "C": "Internal forces can't move the center of mass.",
   "D": "However hard they push, the forces are internal."})

Q("p1_501", 5, "easy", "A 30 N force acts perpendicular to a 0.4 m wrench. What is the torque?", ["12 N·m", "75 N·m", "30.4 N·m", "0.013 N·m"], "A",
  "τ = rF = 0.4 × 30 = 12 N·m.", {"B": "That's F/r.", "C": "Multiply, don't add.", "D": "That's r/F."}, check="0.4*30")
Q("p1_502", 5, "medium", "A 40 kg child sits 1.5 m from a seesaw's pivot. Where must a 60 kg child sit on the other side to balance?", ["1.0 m", "2.25 m", "1.5 m", "0.67 m"], "A",
  "Torques balance: 40(1.5) = 60d, so d = 1.0 m.", {"B": "That's 60(1.5)/40, with the masses swapped.",
  "C": "Equal distances balance only equal masses.", "D": "That's 40/60, missing the 1.5 m."},
  check="40*1.5/60")
Q("p1_503", 5, "medium", "A 6 N·m net torque acts on a wheel with rotational inertia 2 kg·m². What is its angular acceleration?", ["3 rad/s²", "12 rad/s²", "0.33 rad/s²", "8 rad/s²"], "A",
  "α = τ/I = 6/2 = 3 rad/s².", {"B": "Divide, don't multiply.", "C": "That's I/τ.", "D": "Divide, don't add."}, check="6/2")
Q("p1_504", 5, "medium", "A 20 N force pulls on a 0.5 m wrench at 30° to the handle. What is the torque?", ["5 N·m", "10 N·m", "8.66 N·m", "40 N·m"], "A",
  "τ = rF sin θ = 0.5(20)(0.5) = 5 N·m.", {"B": "Only the perpendicular part counts: multiply by sin 30°.",
  "C": "That uses cos 30°. Use the angle between the force and the wrench with sin.", "D": "Multiply by r, don't divide."},
  check="0.5*20*sin(pi/6)")
Q("p1_505", 5, "hard", "A hoop and a solid disk have the same mass and radius. Which is harder to start spinning?", ["The hoop", "The disk",
  "Equally hard", "It depends on the speed"], "A",
  "The hoop's mass is all at the rim, far from the axis, so its rotational inertia (MR²) is twice the disk's (½MR²).",
  {"B": "The disk has mass near the center, which is easier to spin.", "C": "Same mass, but different distribution.",
   "D": "Rotational inertia depends on mass distribution, not speed."})

Q("p1_601", 6, "medium", "A wheel with I = 2 kg·m² spins at 3 rad/s. What is its rotational kinetic energy?", ["9 J", "6 J", "18 J", "3 J"], "A",
  "KE = ½Iω² = ½(2)(9) = 9 J.", {"B": "That's Iω (angular momentum).", "C": "Don't forget the ½.", "D": "Square ω."},
  check="Rational(1, 2)*2*3**2")
Q("p1_602", 6, "medium", "A disk with I = 0.5 kg·m² spins at 8 rad/s. What is its angular momentum?", ["4 kg·m²/s", "16 kg·m²/s", "0.0625 kg·m²/s", "32 kg·m²/s"], "A",
  "L = Iω = 0.5 × 8 = 4 kg·m²/s.", {"B": "That's ω/I.", "C": "That's I/ω.", "D": "That's Iω². Angular momentum is Iω."},
  check="0.5*8")
Q("p1_603", 6, "hard", "A merry-go-round (I = 200 kg·m²) spins at 1 rad/s. A 50 kg child jumps onto its edge, 2 m from the center. What is the new angular speed?",
  ["0.5 rad/s", "0.8 rad/s", "1 rad/s", "2 rad/s"], "A",
  "L is conserved: 200(1) = (200 + 50·2²)ω, so ω = 200/400 = 0.5 rad/s.",
  {"B": "That adds 50 kg × 1 m. The child's inertia is mr² = 50 × 4.", "C": "Adding inertia slows it down.",
   "D": "More inertia means slower, not faster."},
  check="200*1/(200+50*2**2)")
Q("p1_604", 6, "medium", "A ball rolls without slipping. What kinds of kinetic energy does it have?", ["Translational and rotational",
  "Only translational", "Only rotational", "Neither, if it moves steadily"], "A",
  "It moves forward (½mv²) and spins (½Iω²) at the same time.", {"B": "It's also spinning.", "C": "Its center also moves.",
  "D": "Moving objects always have kinetic energy."})
Q("p1_605", 6, "hard", "A solid sphere and a hoop roll from rest down the same ramp. Which reaches the bottom first?", ["The sphere", "The hoop",
  "They tie", "The heavier one"], "A",
  "The sphere has a smaller share of its energy in spinning (I = ⅖MR² vs MR²), so more goes into forward speed.",
  {"B": "The hoop puts more energy into spinning, so it moves forward slower.", "C": "Different shapes split energy differently.",
   "D": "Mass cancels; only the shape matters."})

Q("p1_701", 7, "easy", "An oscillator has period 0.25 s. What is its frequency?", ["4 Hz", "0.25 Hz", "25 Hz", "2 Hz"], "A",
  "f = 1/T = 4 Hz.", {"B": "That's the period.", "C": "f = 1/0.25 = 4.", "D": "f = 1/T, not 1/(2T)."}, check="1/0.25")
Q("p1_702", 7, "medium", "A 2 kg mass oscillates on a spring with k = 200 N/m. What is the period?", ["0.628 s", "0.1 s", "6.28 s", "0.01 s"], "A",
  "T = 2π√(m/k) = 2π(0.1) = 0.628 s.", {"B": "Multiply √(m/k) by 2π.", "C": "√(2/200) = 0.1, so 2π × 0.1.", "D": "Take the square root."},
  check="2*pi*sqrt(2/200)")
Q("p1_703", 7, "medium", "A pendulum's swing is made slightly bigger (still small). What happens to its period?", ["It stays about the same",
  "It increases a lot", "It decreases", "It doubles"], "A",
  "For small swings, T = 2π√(L/g), which doesn't depend on amplitude.", {"B": "Amplitude isn't in the formula for small swings.",
  "C": "A bigger swing moves faster, covering more distance in the same time.", "D": "Only length and g set the period."})
Q("p1_704", 7, "medium", "Where is a mass on a spring moving fastest?", ["At the equilibrium position", "At maximum stretch",
  "At maximum compression", "Halfway to the end"], "A",
  "All the energy is kinetic at equilibrium, where the spring's potential energy is zero.",
  {"B": "It momentarily stops there.", "C": "It momentarily stops there.", "D": "It speeds up all the way to equilibrium."})
Q("p1_705", 7, "hard", "A spring (k = 400 N/m) is compressed 0.05 m and released with a 1 kg mass. What is the mass's top speed?", ["1 m/s", "0.5 m/s", "20 m/s", "2 m/s"], "A",
  "½kx² = ½mv²: v = x√(k/m) = 0.05 × 20 = 1 m/s.", {"B": "That's ½kx² = 0.5 J, energy not speed.", "C": "That's √(k/m); multiply by x.",
  "D": "v = 0.05 × 20 = 1."},
  check="sqrt(400*0.05**2/1)")

Q("p1_801", 8, "easy", "A 200 g object has a volume of 50 cm³. What is its density?", ["4 g/cm³", "10,000 g/cm³", "0.25 g/cm³", "250 g/cm³"], "A",
  "ρ = m/V = 200/50 = 4 g/cm³.", {"B": "Divide, don't multiply.", "C": "That's V/m.", "D": "Divide, don't add."}, check="200/50")
Q("p1_802", 8, "medium", f"What is the gauge pressure 10 m under water (ρ = 1000 kg/m³)? {G}", ["98,000 Pa", "9,800 Pa", "10,000 Pa", "980 Pa"], "A",
  "P = ρgh = 1000(9.8)(10) = 98,000 Pa.", {"B": "Multiply by the depth, 10 m.", "C": "Include g.", "D": "ρgh = 1000 × 9.8 × 10."},
  check="1000*9.8*10")
Q("p1_803", 8, "medium", f"An object of volume 0.002 m³ is fully under water (ρ = 1000 kg/m³). What is the buoyant force? {G}", ["19.6 N", "2 N", "196 N", "0.0196 N"], "A",
  "F_b = ρVg = 1000(0.002)(9.8) = 19.6 N.", {"B": "That's the displaced mass in kg; multiply by g.", "C": "Check the volume: 0.002 m³.",
  "D": "Check the powers of ten: 1000 × 0.002 = 2 kg."},
  check="1000*0.002*9.8")
Q("p1_804", 8, "medium", "Water flows from a wide pipe into one with half the cross-sectional area. What happens to its speed?", ["It doubles", "It halves",
  "It stays the same", "It quadruples"], "A",
  "Continuity: A₁v₁ = A₂v₂. Half the area means twice the speed.", {"B": "The same volume per second must squeeze through a smaller hole.",
  "C": "Flow rate is fixed, so speed changes.", "D": "Speed scales with 1/A, not 1/A²."})
Q("p1_805", 8, "hard", "Air moves faster over the top of a wing than under it. By Bernoulli's principle, what does that create?", ["Lower pressure on top, giving lift",
  "Higher pressure on top, pushing down", "Equal pressure", "More drag but no lift"], "A",
  "Where a fluid moves faster its pressure is lower, so the higher pressure below pushes the wing up.",
  {"B": "Faster fluid has lower pressure.", "C": "Different speeds mean different pressures.", "D": "The pressure difference is lift."})
