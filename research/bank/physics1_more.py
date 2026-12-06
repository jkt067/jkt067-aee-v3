"""AP Physics 1, questions 6–8 per unit. g = 9.8 m/s²."""
from _q import maker

SUBJECT = "ap_physics_1"
QUESTIONS = []
Q = maker(QUESTIONS)
G = "Use g = 9.8 m/s²."

Q("p1_106", 1, "medium", "An object moves at a constant 4 m/s for 5 s. What is the area under its velocity–time graph?", ["20 m", "1.25 m", "9 m", "0 m"], "A",
  "Area = 4 × 5 = 20 m, the displacement.", {"B": "That's 5/4. Multiply instead.", "C": "That adds 4 + 5.", "D": "A moving object has nonzero area."},
  check="4*5")
Q("p1_107", 1, "medium", "A ball rolls off a table. Ignoring air, what happens to its horizontal velocity as it falls?", ["It stays constant",
  "It increases", "It decreases to zero", "It becomes vertical"], "A",
  "No horizontal force acts, so the horizontal velocity doesn't change.",
  {"B": "Gravity only speeds up the vertical motion.", "C": "Nothing pushes back horizontally.", "D": "The horizontal part keeps its value."})
Q("p1_108", 1, "hard", "A car at 20 m/s brakes at 4 m/s². How far does it travel before stopping?", ["50 m", "5 m", "100 m", "80 m"], "A",
  "v² = v₀² − 2ad: 0 = 400 − 8d, so d = 50 m.",
  {"B": "5 s is the stopping time, not the distance.", "C": "Don't forget the 2 in 2ad.", "D": "That multiplies 20 by 4."},
  check="20**2/(2*4)")

Q("p1_207", 2, "medium", f"A 10 kg box sits on a floor with μs = 0.5. What is the largest static friction force? {G}", ["49 N", "98 N", "5 N", "20 N"], "A",
  "f_max = μs·N = 0.5 × 98 = 49 N.", {"B": "That's the normal force. Multiply by μs.", "C": "That's μs × m; include g.",
  "D": "That's 10/0.5. Multiply instead."},
  check="0.5*10*9.8")
Q("p1_208", 2, "medium", "A block rests without sliding on a ramp. Which way does friction on it point?", ["Up the ramp", "Down the ramp",
  "Straight up", "Into the ramp"], "A",
  "Gravity pulls it down the slope; static friction pushes back up the slope.",
  {"B": "That would add to gravity's pull.", "C": "Friction acts along the surface.", "D": "That's the normal force's line, and it points out."})

Q("p1_306", 3, "medium", "How much energy is stored when a spring with k = 50 N/m is stretched 0.2 m?", ["1 J", "10 J", "2 J", "5 J"], "A",
  "U = ½kx² = ½(50)(0.04) = 1 J.", {"B": "That's kx, the force in N.", "C": "Don't forget the ½.", "D": "Square the stretch: 0.04."},
  check="Rational(1, 2)*50*Rational(1, 5)**2")
Q("p1_307", 3, "medium", f"A roller coaster starts from rest at 20 m and drops to 5 m (no friction). How fast is it going? {G}", ["17.1 m/s", "19.8 m/s",
  "9.9 m/s", "12.1 m/s"], "A",
  "It drops 15 m: v = √(2·9.8·15) = 17.1 m/s.", {"B": "That uses the full 20 m drop.", "C": "That's a 5 m drop.",
  "D": "That's √(gh) for 15 m; keep the 2."},
  check="sqrt(2*9.8*15)")
Q("p1_308", 3, "hard", "A 500 N force pulls a crate at a constant 3 m/s. What power does it deliver?", ["1500 W", "167 W", "503 W", "0.006 W"], "A",
  "P = Fv = 500 × 3 = 1500 W.", {"B": "That divides F by v.", "C": "Multiply, don't add.", "D": "That's v/F."},
  check="500*3")

Q("p1_406", 4, "medium", "A force rises from 0 to 100 N and back to 0 over 0.04 s (a triangle on an F–t graph). What is the impulse?", ["2 N·s", "4 N·s", "2500 N·s", "100 N·s"], "A",
  "Impulse = area = ½ × 0.04 × 100 = 2 N·s.", {"B": "That's the rectangle; a triangle is half of it.",
  "C": "That divides by the time.", "D": "That's the peak force."},
  check="Rational(1, 2)*0.04*100")
Q("p1_407", 4, "medium", "Why do airbags reduce injuries?", ["They make the stopping time longer, so the force is smaller",
  "They reduce the change in momentum", "They increase the impulse", "They make the stop faster"], "A",
  "The momentum change is fixed; spreading it over more time lowers the average force.",
  {"B": "The person still goes from moving to stopped.", "C": "The impulse is the same.", "D": "A faster stop means more force."})
Q("p1_408", 4, "hard", "In a perfectly elastic collision, what is conserved?", ["Both momentum and kinetic energy", "Only momentum",
  "Only kinetic energy", "Neither"], "A",
  "Elastic means no kinetic energy is lost; momentum is conserved in any isolated collision.",
  {"B": "That describes inelastic collisions.", "C": "Momentum is always conserved too.", "D": "Both are conserved."})

Q("p1_506", 5, "medium", "A force points straight at the hinge of a door. What torque does it make?", ["Zero", "Maximum", "Half the maximum", "It depends on the force's size"], "A",
  "The lever arm is zero when the force's line passes through the pivot.",
  {"B": "Maximum torque comes from pushing perpendicular, far from the hinge.", "C": "The lever arm is zero, so the torque is zero.",
   "D": "Any size times a zero lever arm is zero."})
Q("p1_507", 5, "medium", "A wheel starts from rest with α = 2 rad/s². What angle does it turn in 3 s?", ["9 rad", "6 rad", "18 rad", "3 rad"], "A",
  "θ = ½αt² = ½(2)(9) = 9 rad.", {"B": "That's ω = αt.", "C": "Don't forget the ½.", "D": "Square the time."},
  check="Rational(1, 2)*2*3**2")
Q("p1_508", 5, "hard", f"A uniform 20 kg beam rests on supports at both ends. What force does each support exert? {G}", ["98 N", "196 N", "49 N", "10 N"], "A",
  "The weight (196 N) acts at the center, so each end holds half: 98 N.",
  {"B": "That's the whole weight on one support.", "C": "That's a quarter of the weight.", "D": "That's half the mass, not the force."},
  check="20*9.8/2")

Q("p1_606", 6, "medium", "A spinning skater pulls in her arms and speeds up. What happens to her rotational kinetic energy?", ["It increases",
  "It decreases", "It stays the same", "It becomes zero"], "A",
  "L is conserved, but KE = L²/(2I) rises as I falls; her muscles do the work.",
  {"B": "Smaller I with the same L means more KE.", "C": "Angular momentum is conserved, not KE.", "D": "She's still spinning."})
Q("p1_607", 6, "medium", "A point 0.4 m from an axle spins at 5 rad/s. What is its linear speed?", ["2 m/s", "12.5 m/s", "0.08 m/s", "5.4 m/s"], "A",
  "v = ωr = 5 × 0.4 = 2 m/s.", {"B": "That divides ω by r.", "C": "That's r/ω.", "D": "Multiply, don't add."},
  check="5*0.4")
Q("p1_608", 6, "hard", "A net torque of 4 N·m acts on a wheel for 3 s. How much does its angular momentum change?", ["12 kg·m²/s", "1.33 kg·m²/s",
  "7 kg·m²/s", "0.75 kg·m²/s"], "A",
  "ΔL = τΔt = 4 × 3 = 12.", {"B": "That divides τ by t.", "C": "Multiply, don't add.", "D": "That's t/τ."},
  check="4*3")

Q("p1_706", 7, "medium", "A pendulum's length is made 4 times longer. What happens to its period?", ["It doubles", "It quadruples", "It halves", "It stays the same"], "A",
  "T ∝ √L, and √4 = 2.", {"B": "T depends on √L, not L.", "C": "Longer pendulums swing more slowly.", "D": "Length does change T."})
Q("p1_707", 7, "medium", "Where is the acceleration of a mass on a spring largest?", ["At maximum displacement", "At equilibrium",
  "Halfway to equilibrium", "It's the same everywhere"], "A",
  "The spring force kx is largest at the ends, so acceleration is too.",
  {"B": "The spring force is zero at equilibrium.", "C": "The force grows all the way out to the ends.", "D": "It changes with position."})
Q("p1_708", 7, "hard", "A 0.5 kg mass on a spring has a period of 1 s. What is k?", ["19.7 N/m", "3.14 N/m", "0.5 N/m", "39.5 N/m"], "A",
  "T = 2π√(m/k), so k = 4π²m/T² = 4π²(0.5) = 19.7 N/m.",
  {"B": "That's π; square 2π and multiply by m.", "C": "That's the mass.", "D": "That uses m = 1 kg; the mass is 0.5 kg."},
  check="4*pi**2*0.5/1**2")

Q("p1_806", 8, "medium", "A boat floats at rest. How does the buoyant force compare with its weight?", ["They are equal", "Buoyancy is larger",
  "Weight is larger", "Buoyancy is zero"], "A",
  "Floating at rest means the forces balance; it displaces its own weight of water.",
  {"B": "Then it would rise.", "C": "Then it would sink.", "D": "Water pushes up on any submerged part."})
Q("p1_807", 8, "medium", "A block with density 600 kg/m³ floats in water (1000 kg/m³). What percent of it is under water?", ["60%", "40%", "100%", "167%"], "A",
  "Fraction submerged = ρ_object/ρ_water = 0.6.", {"B": "That's the part above water.", "C": "It's less dense, so it floats partly out.",
  "D": "That's water/object, upside down."},
  check="100*600/1000")
Q("p1_808", 8, "hard", "Water flows at 3 m/s through a pipe with cross-section 0.02 m². What is the volume flow rate?", ["0.06 m³/s", "150 m³/s",
  "0.0067 m³/s", "3.02 m³/s"], "A",
  "Q = Av = 0.02 × 3 = 0.06 m³/s.", {"B": "That divides v by A.", "C": "That's A/v.", "D": "Multiply, don't add."},
  check="0.02*3")
