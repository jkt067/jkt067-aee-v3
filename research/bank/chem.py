"""AP Chemistry questions. R = 0.08206 L·atm/(mol·K), F = 96,485 C/mol, c(water) = 4.18 J/(g·°C)."""
SUBJECT = "ap_chemistry"
UNITS = {3: "Intermolecular Forces and Properties", 9: "Applications of Thermodynamics"}
QUESTIONS = []


def Q(id, unit, difficulty, prompt, choices, answer, explanation, why_wrong, check=None, antideriv=False):
    QUESTIONS.append(dict(id=id, unit=unit, difficulty=difficulty, prompt=prompt, choices=choices, answer=answer,
                          explanation=explanation, why_wrong=why_wrong, check=check, antideriv=antideriv))


# ---------- Unit 1: Atomic Structure and Properties ----------
Q("ch_101", 1, "easy", "How many moles are in 36.0 g of water (18.0 g/mol)?", ["2.00 mol", "0.500 mol", "648 mol", "18.0 mol"], "A",
  "moles = mass/molar mass = 36.0/18.0 = 2.00 mol.",
  {"B": "That's 18/36, upside down.", "C": "Divide by molar mass, don't multiply.", "D": "18.0 g/mol is the molar mass, not the moles."},
  check="36.0/18.0")
Q("ch_102", 1, "easy", "How many atoms are in 0.500 mol of helium?", ["3.01 × 10²³", "6.02 × 10²³", "1.20 × 10²⁴", "0.500"], "A",
  "atoms = 0.500 × 6.022 × 10²³ = 3.01 × 10²³.",
  {"B": "That's one mole. You have half a mole.", "C": "Multiply by 0.500, don't divide.", "D": "That's the number of moles, not atoms."},
  check="0.5*6.022e23")
Q("ch_103", 1, "medium", "What is the ground-state electron configuration of iron (Z = 26)?",
  ["[Ar] 4s² 3d⁶", "[Ar] 3d⁸", "[Ar] 4s² 4p⁶", "[Kr] 4s² 3d⁶"], "A",
  "After argon (18 electrons), 4s fills before 3d: 4s² holds 2, leaving 6 for 3d.",
  {"B": "Neutral iron fills 4s before 3d. (Fe³⁺ loses the 4s electrons first, but this is neutral Fe.)",
   "C": "After 4s comes 3d, not 4p.", "D": "Krypton has 36 electrons, more than iron's 26."})
Q("ch_104", 1, "medium", "Which atom has the largest atomic radius?", ["K", "Na", "Mg", "Ca"], "A",
  "Radius grows down a group (more shells) and shrinks across a period (more protons pulling). K is lowest and farthest left.",
  {"B": "Na has one fewer shell than K.", "C": "Mg is in period 3 and to the right of Na.",
   "D": "Ca is beside K but has one more proton pulling the same shell in tighter."})
Q("ch_105", 1, "medium", "Which element has the highest first ionization energy?", ["Si", "Na", "Mg", "Al"], "A",
  "Ionization energy rises across a period as nuclear charge grows. Si is farthest right. (Al dips below Mg because its 3p electron is easier to remove.)",
  {"B": "Na has the lowest: one electron outside a filled shell.", "C": "Mg is high, but Si is farther right with more nuclear charge.",
   "D": "Al's lone 3p electron is easier to remove than Mg's 3s electrons, so Al is lower still."})
Q("ch_106", 1, "hard", "In a photoelectron spectrum, which peak has the highest binding energy?",
  ["The 1s electrons", "The valence electrons", "The tallest peak", "The electrons in the highest p sublevel"], "A",
  "1s electrons are closest to the nucleus and least shielded, so they take the most energy to remove.",
  {"B": "Valence electrons are the easiest to remove: the lowest binding energy.",
   "C": "Peak height shows how many electrons are in a sublevel, not how tightly they're held.",
   "D": "Electrons in higher sublevels are farther out and held less tightly."})
Q("ch_107", 1, "hard", "What is the mass percent of carbon in CO₂? (C = 12.01, O = 16.00)", ["27.3%", "72.7%", "33.3%", "50.0%"], "A",
  "Molar mass = 12.01 + 32.00 = 44.01. %C = 12.01/44.01 × 100 = 27.3%.",
  {"B": "That's the oxygen percentage.", "C": "That counts atoms (1 of 3), not mass.",
   "D": "Mass percent uses masses, not a half-and-half split."},
  check="100*12.01/44.01")

# ---------- Unit 2: Molecular and Ionic Compound Structure and Properties ----------
Q("ch_201", 2, "easy", "What is the shape of CH₄?", ["Tetrahedral", "Square planar", "Trigonal planar", "Trigonal pyramidal"], "A",
  "Four bonding pairs and no lone pairs spread out to 109.5°: tetrahedral.",
  {"B": "Square planar needs 4 bonds plus 2 lone pairs.", "C": "Trigonal planar has 3 electron groups, not 4.",
   "D": "Trigonal pyramidal needs one lone pair, like NH₃."})
Q("ch_202", 2, "medium", "What is the shape of NH₃?", ["Trigonal pyramidal", "Trigonal planar", "Tetrahedral", "Bent"], "A",
  "4 electron groups (3 bonds + 1 lone pair). The lone pair isn't counted in the shape: trigonal pyramidal.",
  {"B": "That has no lone pair. N has one.", "C": "The electron geometry is tetrahedral, but the shape names only the atoms.",
   "D": "Bent has two lone pairs, like H₂O."})
Q("ch_203", 2, "medium", "Which molecule is polar?", ["H₂O", "CO₂", "CH₄", "BF₃"], "A",
  "H₂O is bent, so its O–H bond dipoles don't cancel.",
  {"B": "CO₂ is linear; its two dipoles cancel.", "C": "CH₄ is symmetric (tetrahedral); dipoles cancel.",
   "D": "BF₃ is trigonal planar; its three dipoles cancel."})
Q("ch_204", 2, "medium", "What is the formal charge on nitrogen in NH₄⁺?", ["+1", "0", "−1", "+4"], "A",
  "Formal charge = valence − nonbonding − ½(bonding) = 5 − 0 − 4 = +1.",
  {"B": "N has 4 bonds and no lone pairs here, one fewer electron than it owns in a neutral atom.",
   "C": "Formal charge = 5 − 0 − 8/2 = +1, not −1.", "D": "Count half the bonding electrons: 8/2 = 4. 5 − 4 = +1."})
Q("ch_205", 2, "hard", "What is the hybridization of carbon in CO₂?", ["sp", "sp²", "sp³", "sp³d"], "A",
  "Carbon has 2 electron groups (two double bonds), so it's sp, with a 180° angle.",
  {"B": "sp² is for 3 electron groups.", "C": "sp³ is for 4 electron groups.", "D": "sp³d is for 5 electron groups."})
Q("ch_206", 2, "medium", "Which compound has the largest lattice energy?", ["MgO", "NaCl", "KBr", "NaF"], "A",
  "Coulomb's law: lattice energy grows with ion charge and shrinks with ion size. MgO has 2+ and 2− ions, both small.",
  {"B": "Only 1+ and 1− charges.", "C": "Only 1+ and 1−, and both ions are large.",
   "D": "Small ions, but only 1+ and 1− charges. Charge matters most."})
Q("ch_207", 2, "hard", "Why is the H–O–H angle in water (about 104.5°) smaller than 109.5°?",
  ["Lone pairs push the bonding pairs closer together", "Hydrogen atoms attract each other",
   "Oxygen is sp² hybridized", "Water molecules hydrogen-bond to each other"], "A",
  "Lone pairs take up more room than bonding pairs and squeeze the bond angle below the tetrahedral 109.5°.",
  {"B": "The hydrogens repel slightly, if anything.", "C": "Oxygen in water has 4 electron groups: sp³.",
   "D": "Hydrogen bonds are between molecules; they don't set the angle inside one molecule."})

# ---------- Unit 3: Intermolecular Forces and Properties ----------
Q("ch_301", 3, "easy", "What is the strongest intermolecular force between water molecules?",
  ["Hydrogen bonding", "London dispersion", "Ionic bonding", "Covalent bonding"], "A",
  "H bonded to O makes a strong dipole that attracts lone pairs on neighboring O atoms: hydrogen bonding.",
  {"B": "All molecules have dispersion forces, but in water they're weaker than hydrogen bonds.",
   "C": "Water isn't ionic.", "D": "Covalent bonds hold atoms within a molecule, not between molecules."})
Q("ch_302", 3, "medium", "Which has the highest boiling point?", ["C₄H₁₀", "CH₄", "C₂H₆", "C₃H₈"], "A",
  "All are nonpolar, so only London dispersion forces act. They grow with the number of electrons, so the largest molecule boils highest.",
  {"B": "CH₄ is the smallest, so it has the weakest dispersion forces.", "C": "C₂H₆ has fewer electrons than C₄H₁₀.",
   "D": "C₃H₈ is smaller than C₄H₁₀."})
Q("ch_303", 3, "medium", "What pressure does 2.00 mol of an ideal gas exert in 10.0 L at 300 K? (R = 0.08206 L·atm/(mol·K))",
  ["4.92 atm", "49.2 atm", "0.492 atm", "16.4 atm"], "A",
  "P = nRT/V = (2.00)(0.08206)(300)/10.0 = 4.92 atm.",
  {"B": "Divide by the volume, 10.0 L.", "C": "Multiply by T = 300 K: check the arithmetic.", "D": "That divides by 3.00 L. The volume is 10.0 L."},
  check="2.00*0.08206*300/10.0")
Q("ch_304", 3, "medium", "What is the molarity of 0.500 mol of NaCl dissolved to make 250. mL of solution?", ["2.00 M", "0.125 M", "0.00200 M", "125 M"], "A",
  "Molarity = mol/L = 0.500/0.250 = 2.00 M.",
  {"B": "That multiplies moles by liters.", "C": "Convert mL to L: 250. mL = 0.250 L.", "D": "That's 0.500 × 250."},
  check="0.500/0.250")
Q("ch_305", 3, "hard", "50.0 mL of 6.00 M HCl is diluted to 300. mL. What is the new concentration?", ["1.00 M", "36.0 M", "0.167 M", "5.00 M"], "A",
  "M₁V₁ = M₂V₂: (6.00)(50.0) = M₂(300.), so M₂ = 1.00 M.",
  {"B": "Diluting lowers the concentration. Divide by the new volume.", "C": "That's upside down: 50/300.",
   "D": "Dilution divides; it doesn't subtract: 6.00 × 50.0/300. = 1.00 M."},
  check="6.00*50.0/300")
Q("ch_306", 3, "medium", "How many times faster does helium (4.00 g/mol) effuse than methane (16.04 g/mol)?", ["2", "4", "0.5", "0.25"], "A",
  "Graham's law: rate₁/rate₂ = √(M₂/M₁) = √(16.04/4.00) ≈ 2.",
  {"B": "Take the square root of the mass ratio.", "C": "Lighter gases effuse faster, so the ratio is above 1.",
   "D": "The ratio is √(16/4), above 1."},
  check="sqrt(16.04/4.00)")
Q("ch_307", 3, "hard", "Under which conditions does a real gas behave least like an ideal gas?",
  ["High pressure and low temperature", "Low pressure and high temperature", "Low pressure and low temperature", "High pressure and high temperature"], "A",
  "Crowded molecules (high P) take up real space, and slow molecules (low T) feel each other's attractions more.",
  {"B": "Those are the most ideal conditions.", "C": "Low pressure keeps the molecules far apart, which helps.",
   "D": "High temperature lets molecules overcome attractions, which helps."})
Q("ch_308", 3, "medium", "A solution with concentration 0.020 M has absorbance 0.40. What is the absorbance at 0.030 M (same cell and wavelength)?",
  ["0.60", "0.27", "0.40", "0.80"], "A",
  "Beer's law: A = εbc, so A is proportional to c. 0.40 × (0.030/0.020) = 0.60.",
  {"B": "Higher concentration means higher absorbance.", "C": "Absorbance changes with concentration.",
   "D": "That doubles it. The concentration went up by 1.5 times, not 2."},
  check="0.40*0.030/0.020")

# ---------- Unit 4: Chemical Reactions ----------
Q("ch_401", 4, "easy", "When C₃H₈ + O₂ → CO₂ + H₂O is balanced with whole numbers, what is the coefficient of O₂?", ["5", "3", "4", "10"], "A",
  "C₃H₈ + 5O₂ → 3CO₂ + 4H₂O. Oxygen on the right: 3(2) + 4(1) = 10 atoms, so 5 O₂.",
  {"B": "3 is the coefficient of CO₂.", "C": "4 is the coefficient of H₂O.", "D": "10 is the number of O atoms. Each O₂ has 2."},
  check="(3*2+4)/2")
Q("ch_402", 4, "medium", "For 2H₂ + O₂ → 2H₂O, how many moles of water can form from 4.0 mol H₂ and 1.0 mol O₂?", ["2.0 mol", "4.0 mol", "1.0 mol", "5.0 mol"], "A",
  "O₂ is limiting: 4.0 mol H₂ would need 2.0 mol O₂. 1.0 mol O₂ makes 2.0 mol H₂O.",
  {"B": "That assumes H₂ runs out first. Check which reactant limits.", "C": "1 mol O₂ makes 2 mol H₂O (ratio 1:2).",
   "D": "Product comes from the limiting reactant, not the sum."},
  check="2*1.0")
Q("ch_403", 4, "medium", "What is the net ionic equation for mixing AgNO₃(aq) and NaCl(aq)?",
  ["Ag⁺(aq) + Cl⁻(aq) → AgCl(s)", "Na⁺(aq) + NO₃⁻(aq) → NaNO₃(s)", "AgNO₃ + NaCl → AgCl + NaNO₃", "Ag⁺ + NO₃⁻ → AgNO₃(s)"], "A",
  "AgCl is insoluble; Na⁺ and NO₃⁻ are spectators and drop out.",
  {"B": "NaNO₃ is soluble; those ions are spectators.", "C": "That's the molecular equation, with spectators included.",
   "D": "Nitrates are soluble."})
Q("ch_404", 4, "medium", "What is the oxidation number of Mn in KMnO₄?", ["+7", "+4", "+2", "−1"], "A",
  "K is +1 and each O is −2: +1 + Mn + 4(−2) = 0, so Mn = +7.",
  {"B": "Four oxygens give −8, and K gives +1, so Mn must be +7.", "C": "That's Mn in Mn²⁺.", "D": "−1 is the charge of the MnO₄⁻ ion, not Mn."})
Q("ch_405", 4, "hard", "25.0 mL of HCl is neutralized by 20.0 mL of 0.150 M NaOH. What is the concentration of the HCl?", ["0.120 M", "0.188 M", "0.150 M", "3.00 M"], "A",
  "mol NaOH = 0.0200 × 0.150 = 0.00300 mol = mol HCl. [HCl] = 0.00300/0.0250 = 0.120 M.",
  {"B": "That's (0.150)(25.0)/20.0, with the volumes swapped.", "C": "The volumes differ, so the concentrations do too.",
   "D": "20.0 × 0.150 = 3.00 is millimoles of NaOH. Divide by 25.0 mL to get molarity."},
  check="0.150*20.0/25.0")
Q("ch_406", 4, "hard", "How many grams of CO₂ form when 16.0 g of CH₄ burns completely? (CH₄ = 16.04, CO₂ = 44.01 g/mol)", ["43.9 g", "16.0 g", "88.0 g", "22.0 g"], "A",
  "16.0 g CH₄ = 0.998 mol. CH₄ + 2O₂ → CO₂ + 2H₂O, so 0.998 mol CO₂ × 44.01 = 43.9 g.",
  {"B": "Mass isn't conserved per substance; convert through moles.", "C": "The ratio of CH₄ to CO₂ is 1:1, not 1:2.",
   "D": "The ratio is 1:1, so don't halve it."},
  check="16.0/16.04*44.01")

# ---------- Unit 5: Kinetics ----------
Q("ch_501", 5, "easy", "How does a catalyst speed up a reaction?",
  ["It lowers the activation energy", "It raises the temperature", "It makes the reaction more exothermic", "It shifts the equilibrium toward products"], "A",
  "A catalyst offers a different path with a lower energy barrier, so more collisions succeed.",
  {"B": "A catalyst doesn't change the temperature.", "C": "ΔH stays the same; only the barrier changes.",
   "D": "It speeds up both directions equally, so the equilibrium doesn't shift."})
Q("ch_502", 5, "medium", "Rate = k[A]². If [A] doubles, the rate is multiplied by:", ["4", "2", "8", "1"], "A",
  "Second order: (2)² = 4.", {"B": "That's first order.", "C": "That's third order.", "D": "That's zero order."},
  check="2**2")
Q("ch_503", 5, "medium", "A first-order reaction has k = 0.0693 s⁻¹. What is its half-life?", ["10.0 s", "0.0693 s", "14.4 s", "5.00 s"], "A",
  "t½ = ln 2 / k = 0.693/0.0693 = 10.0 s.",
  {"B": "That's k itself.", "C": "That's 1/k. Multiply by ln 2.", "D": "Use ln 2 ≈ 0.693, not 0.35."},
  check="log(2)/0.0693")
Q("ch_504", 5, "medium", "Doubling [A] doubles the rate. Doubling [B] leaves the rate unchanged. What is the rate law?",
  ["Rate = k[A]", "Rate = k[A][B]", "Rate = k[A]²", "Rate = k[B]"], "A",
  "First order in A (doubles → doubles), zero order in B (no change).",
  {"B": "Then doubling [B] would double the rate.", "C": "Then doubling [A] would quadruple the rate.",
   "D": "B has no effect on the rate."})
Q("ch_505", 5, "hard", "What percent of a first-order reactant remains after 3 half-lives?", ["12.5%", "25.0%", "33.3%", "6.25%"], "A",
  "Each half-life halves it: (1/2)³ = 1/8 = 12.5%.",
  {"B": "That's after 2 half-lives.", "C": "It halves each time; it doesn't lose a third.", "D": "That's after 4 half-lives."},
  check="100*Rational(1, 2)**3")
Q("ch_506", 5, "hard", "What are the units of k for a second-order reaction (rate in M/s)?", ["M⁻¹s⁻¹", "s⁻¹", "M s⁻¹", "M⁻²s⁻¹"], "A",
  "M/s = k·M², so k has units M⁻¹s⁻¹.", {"B": "That's first order.", "C": "That's zero order.", "D": "That's third order."})
Q("ch_507", 5, "medium", "A plot of ln[A] vs. time is a straight line. What is the order in A?", ["First", "Zero", "Second", "Third"], "A",
  "The first-order integrated law is ln[A] = −kt + ln[A]₀: linear in t.",
  {"B": "Zero order gives a straight line for [A] vs. t.", "C": "Second order gives a straight line for 1/[A] vs. t.",
   "D": "Third order isn't tested this way."})

# ---------- Unit 6: Thermodynamics ----------
Q("ch_601", 6, "easy", "How much heat does 50.0 g of water absorb when warming from 20.0°C to 30.0°C? (c = 4.18 J/(g·°C))", ["2090 J", "209 J", "6270 J", "4.18 J"], "A",
  "q = mcΔT = (50.0)(4.18)(10.0) = 2090 J.",
  {"B": "ΔT is 10.0°C; multiply by it.", "C": "That uses 30°C instead of ΔT = 10°C.", "D": "That's c alone."},
  check="50.0*4.18*10.0")
Q("ch_602", 6, "medium", "In an exothermic reaction, what are the sign of ΔH and the effect on the surroundings?",
  ["ΔH < 0; surroundings warm up", "ΔH > 0; surroundings warm up", "ΔH < 0; surroundings cool down", "ΔH > 0; surroundings cool down"], "A",
  "The system releases heat (ΔH negative), and that heat flows into the surroundings.",
  {"B": "Positive ΔH means heat is absorbed (endothermic).", "C": "Released heat warms the surroundings.",
   "D": "That describes an endothermic reaction."})
Q("ch_603", 6, "medium",
  "C + O₂ → CO₂ has ΔH = −394 kJ. CO + ½O₂ → CO₂ has ΔH = −283 kJ. What is ΔH for C + ½O₂ → CO?", ["−111 kJ", "−677 kJ", "+111 kJ", "−394 kJ"], "A",
  "Hess's law: keep reaction 1, reverse reaction 2 (+283 kJ). Sum: −394 + 283 = −111 kJ.",
  {"B": "Reverse the second reaction (flip its sign) before adding.", "C": "−394 + 283 is negative.",
   "D": "That's reaction 1 alone; you also need the reversed reaction 2."},
  check="-394-(-283)")
Q("ch_604", 6, "medium", "Use bond enthalpies (H–H 436, Cl–Cl 243, H–Cl 432 kJ/mol) to estimate ΔH for H₂ + Cl₂ → 2HCl.", ["−185 kJ", "+185 kJ", "−247 kJ", "+247 kJ"], "A",
  "ΔH = bonds broken − bonds formed = (436 + 243) − 2(432) = 679 − 864 = −185 kJ.",
  {"B": "It's broken − formed, not formed − broken.", "C": "Two H–Cl bonds form: count 432 twice.",
   "D": "Count both H–Cl bonds, and subtract formed from broken."},
  check="(436+243)-2*432")
Q("ch_605", 6, "hard",
  "A 100. g metal at 90.0°C is dropped into 200. g of water at 20.0°C. Both end at 23.0°C. What is the metal's specific heat? (c of water = 4.18 J/(g·°C))",
  ["0.374 J/g·°C", "4.18 J/g·°C", "0.125 J/g·°C", "2.68 J/g·°C"], "A",
  "Heat gained by water = 200(4.18)(3.0) = 2508 J = heat lost by metal = 100·c·67.0. c = 0.374 J/(g·°C).",
  {"B": "That's water's specific heat.", "C": "The metal's ΔT is 90 − 23 = 67°C; recheck which ΔT goes with which.",
   "D": "That's upside down: divide the water's heat (2508 J) by the metal's mass × ΔT (6700)."},
  check="200*4.18*3/(100*67)")
Q("ch_606", 6, "medium", "What is the standard enthalpy of formation of O₂(g)?", ["0 kJ/mol", "−249 kJ/mol", "+498 kJ/mol", "−286 kJ/mol"], "A",
  "Elements in their standard states have ΔH°f = 0 by definition.",
  {"B": "That's not O₂; elements in their standard state are 0.", "C": "498 kJ/mol is the O=O bond enthalpy.",
   "D": "−286 kJ/mol is ΔH°f of liquid water."})
Q("ch_607", 6, "hard",
  "ΔH°f values: CH₄(g) −74.8, CO₂(g) −393.5, H₂O(l) −285.8 kJ/mol. What is ΔH° for CH₄ + 2O₂ → CO₂ + 2H₂O(l)?",
  ["−890.3 kJ", "−604.5 kJ", "−754.5 kJ", "+890.3 kJ"], "A",
  "Products − reactants: [−393.5 + 2(−285.8)] − [−74.8 + 0] = −965.1 + 74.8 = −890.3 kJ.",
  {"B": "Multiply water's ΔH°f by 2.", "C": "Subtract the reactants' value: −965.1 − (−74.8).",
   "D": "Combustion releases heat; it's products − reactants, giving a negative value."},
  check="(-393.5+2*(-285.8))-(-74.8)")

# ---------- Unit 7: Equilibrium ----------
Q("ch_701", 7, "easy", "What is the equilibrium expression for N₂(g) + 3H₂(g) ⇌ 2NH₃(g)?",
  ["K = [NH₃]²/([N₂][H₂]³)", "K = [N₂][H₂]³/[NH₃]²", "K = 2[NH₃]/(3[H₂][N₂])", "K = [NH₃]/([N₂][H₂])"], "A",
  "Products over reactants, each raised to its coefficient.",
  {"B": "That's upside down (it's 1/K).", "C": "Coefficients become exponents, not multipliers.", "D": "Include the coefficients as exponents."})
Q("ch_702", 7, "medium", "For N₂(g) + 3H₂(g) ⇌ 2NH₃(g), what happens when the pressure is increased by shrinking the container?",
  ["It shifts toward NH₃", "It shifts toward N₂ and H₂", "Nothing", "K increases"], "A",
  "Le Châtelier: higher pressure favors the side with fewer gas moles: 2 on the right vs 4 on the left.",
  {"B": "The left side has more gas moles (4).", "C": "The two sides have different numbers of gas moles, so it shifts.",
   "D": "Only temperature changes K."})
Q("ch_703", 7, "medium", "At some moment, Q < K. What happens?",
  ["The reaction proceeds forward", "The reaction proceeds in reverse", "It's at equilibrium", "K decreases to match Q"], "A",
  "Q < K means too few products for now, so the reaction makes more.",
  {"B": "That's when Q > K.", "C": "That's when Q = K.", "D": "K is fixed at a given temperature; Q moves toward it."})
Q("ch_704", 7, "hard", "H₂(g) + I₂(g) ⇌ 2HI(g) has K = 64. Starting with 1.0 M H₂ and 1.0 M I₂ and no HI, what is [HI] at equilibrium?",
  ["1.6 M", "0.80 M", "8.0 M", "0.20 M"], "A",
  "(2x)²/(1 − x)² = 64, so 2x/(1 − x) = 8 and x = 0.80. [HI] = 2x = 1.6 M.",
  {"B": "That's x. [HI] = 2x.", "C": "Take the square root of 64, then solve; [HI] can't exceed 2.0 M here.",
   "D": "That's 1 − x, the leftover H₂."},
  check="2*solve(2*x/(1-x)-8, x)[0]")
Q("ch_705", 7, "hard", "Ksp of AgCl is 1.8 × 10⁻¹⁰. What is its molar solubility in pure water?", ["1.34 × 10⁻⁵ M", "1.8 × 10⁻¹⁰ M", "9.0 × 10⁻¹¹ M", "3.6 × 10⁻¹⁰ M"], "A",
  "Ksp = s², so s = √(1.8 × 10⁻¹⁰) = 1.34 × 10⁻⁵ M.",
  {"B": "That's Ksp. Take the square root.", "C": "Ksp = s·s, not 2s.", "D": "Take the square root, don't double."},
  check="sqrt(1.8e-10)")
Q("ch_706", 7, "medium", "A reaction has K = 4.0. What is K for the reverse reaction?", ["0.25", "4.0", "−4.0", "16"], "A",
  "Reversing a reaction inverts K: 1/4.0 = 0.25.",
  {"B": "Reversing changes K.", "C": "K is never negative.", "D": "Squaring is for doubling the coefficients."},
  check="1/4.0")
Q("ch_707", 7, "medium", "Solid NaCl is added to a saturated AgCl solution. What happens to the amount of dissolved AgCl?",
  ["It decreases", "It increases", "It stays the same", "Ksp changes"], "A",
  "Common ion effect: extra Cl⁻ pushes AgCl(s) ⇌ Ag⁺ + Cl⁻ to the left, so less AgCl stays dissolved.",
  {"B": "Adding a product ion shifts the equilibrium back toward the solid.",
   "C": "The added Cl⁻ shifts the equilibrium.", "D": "Ksp only changes with temperature."})

# ---------- Unit 8: Acids and Bases ----------
Q("ch_801", 8, "easy", "What is the pH of 0.010 M HCl?", ["2.00", "1.00", "0.010", "12.00"], "A",
  "HCl is a strong acid, so [H⁺] = 0.010 M. pH = −log(0.010) = 2.00.",
  {"B": "−log(10⁻²) = 2.", "C": "That's [H⁺], not pH.", "D": "That's the pH of 0.010 M NaOH, a base."},
  check="-log(0.010, 10)")
Q("ch_802", 8, "easy", "At 25°C a solution has pOH = 3.00. What is its pH?", ["11.00", "3.00", "7.00", "17.00"], "A",
  "pH + pOH = 14.00, so pH = 11.00.",
  {"B": "That's the pOH.", "C": "Only neutral solutions have pH 7.", "D": "Subtract from 14, don't add."},
  check="14-3")
Q("ch_803", 8, "medium", "What is the conjugate base of HSO₄⁻?", ["SO₄²⁻", "H₂SO₄", "HSO₄", "OH⁻"], "A",
  "A conjugate base is the acid minus one H⁺: HSO₄⁻ → SO₄²⁻.",
  {"B": "That's the conjugate acid (one H⁺ added).", "C": "Removing H⁺ also lowers the charge by one.",
   "D": "OH⁻ is water's conjugate base."})
Q("ch_804", 8, "medium", "What is the pH of 0.10 M of a weak acid with Ka = 1.0 × 10⁻⁵?", ["3.00", "1.00", "5.00", "6.00"], "A",
  "[H⁺] ≈ √(Ka·C) = √(1.0 × 10⁻⁶) = 1.0 × 10⁻³. pH = 3.00.",
  {"B": "That treats it as a strong acid.", "C": "That's pKa, not pH.", "D": "Take the square root of Ka·C."},
  check="-log(sqrt(1.0e-5*0.10), 10)")
Q("ch_805", 8, "medium", "A buffer has twice as many moles of acetate as acetic acid (pKa = 4.74). What is its pH?", ["5.04", "4.74", "4.44", "9.48"], "A",
  "Henderson–Hasselbalch: pH = pKa + log([A⁻]/[HA]) = 4.74 + log 2 = 5.04.",
  {"B": "That's when the two are equal.", "C": "Base over acid, not acid over base.", "D": "Add log 2, don't double pKa."},
  check="4.74+log(2, 10)")
Q("ch_806", 8, "hard", "Acetic acid is titrated with NaOH. What is the pH at the equivalence point?",
  ["Greater than 7", "Exactly 7", "Less than 7", "Equal to the pKa"], "A",
  "At equivalence the solution is acetate, a weak base, so the pH is above 7.",
  {"B": "pH 7 at equivalence is for strong acid + strong base.", "C": "The acid is used up; acetate makes it basic.",
   "D": "pH = pKa at the half-equivalence point."})
Q("ch_807", 8, "hard", "What is the pH of 0.020 M Ba(OH)₂?", ["12.60", "12.30", "1.40", "1.70"], "A",
  "Each Ba(OH)₂ gives 2 OH⁻: [OH⁻] = 0.040 M. pOH = 1.40, so pH = 12.60.",
  {"B": "That uses 0.020 M OH⁻. Ba(OH)₂ releases two OH⁻ each.", "C": "That's the pOH.", "D": "That's the pOH for 0.020 M OH⁻."},
  check="14+log(0.040, 10)")
Q("ch_808", 8, "medium", "Which is the strongest acid?", ["HI", "HF", "HCl", "HBr"], "A",
  "Down the halogen group the H–X bond gets longer and weaker, so HI gives up H⁺ most easily.",
  {"B": "HF is a weak acid: its H–F bond is very strong.", "C": "HCl is strong, but HI is stronger.", "D": "HBr is strong, but HI is stronger."})

# ---------- Unit 9: Applications of Thermodynamics ----------
Q("ch_901", 9, "easy", "Which process increases entropy?", ["H₂O(l) → H₂O(g)", "H₂O(g) → H₂O(l)", "H₂O(l) → H₂O(s)", "2H₂(g) + O₂(g) → 2H₂O(l)"], "A",
  "A gas has far more ways to arrange its particles than a liquid, so boiling raises entropy.",
  {"B": "Condensing goes from gas to liquid: entropy drops.", "C": "Freezing makes the particles more ordered.",
   "D": "3 moles of gas become liquid: entropy drops."})
Q("ch_902", 9, "medium", "ΔH = −50.0 kJ and ΔS = −100. J/K at 300. K. What is ΔG?", ["−20.0 kJ", "−80.0 kJ", "+29950 kJ", "−50.0 kJ"], "A",
  "ΔG = ΔH − TΔS = −50.0 − (300)(−0.100) = −50.0 + 30.0 = −20.0 kJ. (Convert J to kJ.)",
  {"B": "−TΔS is positive here because ΔS is negative.", "C": "Convert ΔS to kJ/K: −0.100.",
   "D": "Include the −TΔS term."},
  check="-50.0-300*(-100.0)/1000")
Q("ch_903", 9, "medium", "A reaction has ΔH > 0 and ΔS > 0. When is it spontaneous?", ["At high temperature", "At low temperature", "Always", "Never"], "A",
  "ΔG = ΔH − TΔS becomes negative once TΔS outweighs ΔH, which takes a high T.",
  {"B": "At low T, the positive ΔH dominates, so ΔG > 0.", "C": "Always is for ΔH < 0 and ΔS > 0.",
   "D": "Never is for ΔH > 0 and ΔS < 0."})
Q("ch_904", 9, "hard", "ΔH = +40.0 kJ and ΔS = +100. J/K. At what temperature does ΔG = 0?", ["400. K", "0.400 K", "4000 K", "40.0 K"], "A",
  "T = ΔH/ΔS = 40,000 J / 100 J/K = 400 K.",
  {"B": "Convert kJ to J (or J to kJ) so the units match.", "C": "40,000/100 = 400.", "D": "Convert 40.0 kJ to 40,000 J."},
  check="40000/100")
Q("ch_905", 9, "medium", "E°(Cu²⁺/Cu) = +0.34 V and E°(Zn²⁺/Zn) = −0.76 V. What is E°cell for a Zn–Cu galvanic cell?", ["1.10 V", "0.42 V", "−1.10 V", "−0.42 V"], "A",
  "E°cell = E°cathode − E°anode = 0.34 − (−0.76) = 1.10 V.",
  {"B": "That subtracts the magnitudes. Subtract the signed values.", "C": "A galvanic cell has a positive E°cell.",
   "D": "That adds the two values. Subtract the anode's from the cathode's."},
  check="0.34-(-0.76)")
Q("ch_906", 9, "hard", "A cell transfers 2 mol of electrons with E° = 1.10 V. What is ΔG°? (F = 96,485 C/mol)", ["−212 kJ", "−106 kJ", "+212 kJ", "−212,000 kJ"], "A",
  "ΔG° = −nFE° = −(2)(96,485)(1.10) = −212,267 J ≈ −212 kJ.",
  {"B": "Include n = 2.", "C": "A positive E° gives a negative ΔG°.", "D": "Convert J to kJ: divide by 1000."},
  check="-2*96485*1.10/1000")
Q("ch_907", 9, "hard", "A reaction has ΔG° < 0. What does that tell you about K?", ["K > 1", "K < 1", "K = 1", "K = 0"], "A",
  "ΔG° = −RT ln K. Negative ΔG° means ln K > 0, so K > 1: products are favored at equilibrium.",
  {"B": "That's for ΔG° > 0.", "C": "That's for ΔG° = 0.", "D": "K is never 0."})
Q("ch_908", 9, "medium", "How much charge is needed to deposit 1.00 mol of Cu from Cu²⁺? (F = 96,485 C/mol)",
  ["1.93 × 10⁵ C", "9.65 × 10⁴ C", "3.86 × 10⁵ C", "4.82 × 10⁴ C"], "A",
  "Cu²⁺ + 2e⁻ → Cu: 2.00 mol of electrons × 96,485 = 1.93 × 10⁵ C.",
  {"B": "Each Cu needs 2 electrons.", "C": "Each Cu needs 2 electrons, not 4.", "D": "Multiply by 2, don't divide."},
  check="2*96485")
