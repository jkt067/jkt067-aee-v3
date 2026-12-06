"""AP Biology."""
from _q import maker

SUBJECT = "ap_biology"
UNITS = {1: "Chemistry of Life", 2: "Cell Structure and Function", 3: "Cellular Energetics", 4: "Cell Communication and Cell Cycle",
         5: "Heredity", 6: "Gene Expression and Regulation", 7: "Natural Selection", 8: "Ecology"}
QUESTIONS = []
Q = maker(QUESTIONS)

Q("bi_101", 1, "easy", "What property of water lets it hold a lot of heat with only a small temperature change?", ["High specific heat from hydrogen bonding",
  "Its low density as a solid", "Its nonpolar structure", "Its covalent bonds breaking easily"], "A",
  "Heat first breaks hydrogen bonds between water molecules before it speeds the molecules up, so the temperature rises slowly.",
  {"B": "That explains why ice floats.", "C": "Water is polar.", "D": "Heating water doesn't break its covalent O–H bonds."})
Q("bi_102", 1, "medium", "Which bond links amino acids together in a protein?", ["Peptide bond", "Glycosidic bond", "Phosphodiester bond", "Ester bond in a triglyceride"], "A",
  "A dehydration reaction joins the carboxyl group of one amino acid to the amino group of the next: a peptide bond.",
  {"B": "Glycosidic bonds join sugars.", "C": "Phosphodiester bonds join nucleotides.", "D": "Ester bonds join glycerol to fatty acids."})
Q("bi_103", 1, "medium", "Which molecule carries hereditary information and contains the sugar deoxyribose?", ["DNA", "RNA", "ATP", "Cellulose"], "A",
  "DNA nucleotides contain deoxyribose; RNA contains ribose.", {"B": "RNA has ribose.", "C": "ATP has ribose and carries energy, not genes.",
  "D": "Cellulose is a glucose polymer."})
Q("bi_104", 1, "medium", "Which level of protein structure is held together mainly by hydrogen bonds in the backbone, forming α-helices and β-sheets?",
  ["Secondary", "Primary", "Tertiary", "Quaternary"], "A",
  "Secondary structure comes from backbone hydrogen bonds folding the chain into helices and sheets.",
  {"B": "Primary is the amino acid sequence.", "C": "Tertiary comes from R-group interactions.", "D": "Quaternary is multiple chains together."})
Q("bi_105", 1, "hard", "Phospholipids form a bilayer in water. Why?", ["Their hydrophobic tails avoid water while their hydrophilic heads face it",
  "Their tails are polar and attract water", "They form covalent bonds with water", "Their heads are nonpolar"], "A",
  "The tails cluster inside, away from water; the charged phosphate heads face the water on both sides.",
  {"B": "The tails are nonpolar.", "C": "The arrangement comes from hydrophobic interactions, not new covalent bonds.", "D": "The heads are polar."})

Q("bi_201", 2, "easy", "Which organelle makes most of a eukaryotic cell's ATP?", ["Mitochondrion", "Ribosome", "Golgi apparatus", "Lysosome"], "A",
  "Cellular respiration's last stages, which make most ATP, happen in mitochondria.",
  {"B": "Ribosomes make proteins.", "C": "The Golgi modifies and ships proteins.", "D": "Lysosomes break down materials."})
Q("bi_202", 2, "medium", "A cell is placed in a solution with a higher solute concentration than its cytoplasm. What happens?", ["Water leaves the cell and it shrinks",
  "Water enters and it swells", "Nothing", "Solutes leave the cell by osmosis"], "A",
  "The solution is hypertonic, so water moves out by osmosis toward the higher solute concentration.",
  {"B": "That happens in a hypotonic solution.", "C": "There's a concentration difference, so water moves.", "D": "Osmosis is the movement of water."})
Q("bi_203", 2, "medium", "Why do cells stay small?", ["Surface area grows more slowly than volume", "Large cells can't have nuclei",
  "DNA limits size directly", "Membranes can't stretch"], "A",
  "As a cell grows, volume rises faster than surface area, so the membrane can't exchange materials fast enough.",
  {"B": "Size isn't limited by whether there's a nucleus.", "C": "The main limit is exchange across the surface.", "D": "The limit is the SA:V ratio."})
Q("bi_204", 2, "medium", "Which moves substances against their concentration gradient?", ["Active transport using ATP", "Simple diffusion",
  "Facilitated diffusion", "Osmosis"], "A",
  "Moving from low to high concentration takes energy, like the sodium-potassium pump.",
  {"B": "Diffusion goes down the gradient.", "C": "Channels and carriers without energy go down the gradient.", "D": "Osmosis is passive water movement."})
Q("bi_205", 2, "hard", "What supports the endosymbiont theory for mitochondria?", ["They have their own circular DNA and double membranes",
  "They are found in all prokaryotes", "They make proteins with the nucleus's ribosomes only", "They lack membranes"], "A",
  "Circular DNA, bacteria-like ribosomes, and a double membrane suggest they came from engulfed bacteria.",
  {"B": "Prokaryotes don't have mitochondria.", "C": "They have their own ribosomes.", "D": "They have two membranes."})

Q("bi_301", 3, "easy", "Where does the Calvin cycle happen?", ["The stroma of the chloroplast", "The thylakoid membrane", "The mitochondrial matrix", "The cytoplasm"], "A",
  "The light reactions run on thylakoid membranes; the Calvin cycle runs in the stroma around them.",
  {"B": "That's where the light reactions happen.", "C": "That's where the Krebs cycle runs.", "D": "Glycolysis runs in the cytoplasm."})
Q("bi_302", 3, "medium", "What does an enzyme do to a reaction?", ["Lowers its activation energy", "Makes it release more energy",
  "Shifts the equilibrium", "Gets used up"], "A",
  "Enzymes speed reactions by lowering the energy barrier; ΔG stays the same.",
  {"B": "ΔG doesn't change.", "C": "Equilibrium doesn't change; it's reached faster.", "D": "Enzymes are reused."})
Q("bi_303", 3, "medium", "What is the final electron acceptor in aerobic respiration?", ["Oxygen", "NAD⁺", "Glucose", "Carbon dioxide"], "A",
  "O₂ accepts electrons at the end of the electron transport chain, forming water.",
  {"B": "NAD⁺ carries electrons to the chain.", "C": "Glucose is the electron source.", "D": "CO₂ is a waste product."})
Q("bi_304", 3, "medium", "A competitive inhibitor is added. What can overcome it?", ["Adding more substrate", "Raising the temperature a lot",
  "Removing the enzyme", "Adding a noncompetitive inhibitor"], "A",
  "It competes for the active site, so more substrate outcompetes it.", {"B": "Too much heat denatures the enzyme.",
  "C": "Then there's no reaction.", "D": "That would slow it more."})
Q("bi_305", 3, "hard", "How does the electron transport chain make ATP?", ["It pumps H⁺ across a membrane, and H⁺ flowing back through ATP synthase makes ATP",
  "Electrons bind directly to ADP", "Oxygen is converted to ATP", "Glucose is split by ATP synthase"], "A",
  "This is chemiosmosis: the H⁺ gradient powers ATP synthase.", {"B": "Electrons power the pumps; they don't attach to ADP.",
  "C": "Oxygen becomes water.", "D": "Glucose is split in glycolysis."})

Q("bi_401", 4, "easy", "In which phase of mitosis do sister chromatids separate?", ["Anaphase", "Metaphase", "Prophase", "Telophase"], "A",
  "In anaphase, the chromatids are pulled to opposite poles.", {"B": "In metaphase they line up.",
  "C": "In prophase chromosomes condense.", "D": "In telophase new nuclei form."})
Q("bi_402", 4, "medium", "A signal molecule can't cross the membrane. How does it affect the cell?", ["It binds a receptor on the surface that relays the signal inside",
  "It enters through the nucleus", "It changes the DNA directly", "It can't affect the cell"], "A",
  "Membrane receptors start a transduction pathway inside the cell.", {"B": "It can't get in.",
  "C": "It acts through a pathway, not directly on DNA.", "D": "Receptors let it act from outside."})
Q("bi_403", 4, "medium", "What is a second messenger?", ["A small molecule like cAMP that relays a signal inside the cell",
  "The signal molecule outside the cell", "The receptor protein", "The cell's response"], "A",
  "The first messenger is outside; second messengers like cAMP and Ca²⁺ spread the signal inside.",
  {"B": "That's the first messenger (ligand).", "C": "The receptor receives the signal.", "D": "The response comes after the pathway."})
Q("bi_404", 4, "medium", "Cells with a damaged p53 gene often become cancerous. Why?", ["p53 normally stops the cell cycle when DNA is damaged",
  "p53 speeds up cell division", "p53 makes ATP", "p53 builds the spindle"], "A",
  "p53 is a tumor suppressor: it halts division or triggers cell death when DNA is damaged.",
  {"B": "That describes an oncogene.", "C": "That's not its job.", "D": "That's not its job."})
Q("bi_405", 4, "hard", "Blood glucose rises; insulin is released and glucose falls back to normal. What kind of feedback is this?", ["Negative feedback",
  "Positive feedback", "Feedforward amplification", "No feedback"], "A",
  "The response reverses the change, bringing the level back toward a set point.",
  {"B": "Positive feedback amplifies the change.", "C": "The response opposes the change.", "D": "The output acts on the input."})

Q("bi_501", 5, "easy", "Two heterozygous parents (Aa × Aa) have children. What fraction is expected to be aa?", ["1/4", "1/2", "3/4", "0"], "A",
  "Punnett square: AA, Aa, Aa, aa. One in four is aa.", {"B": "That's the heterozygous fraction.",
  "C": "That's the fraction showing the dominant trait.", "D": "Each parent can pass a, so aa happens 1 time in 4."},
  check="Rational(1, 4)")
Q("bi_502", 5, "medium", "AaBb × AaBb, with the genes on different chromosomes. What fraction of offspring show both dominant traits?", ["9/16", "3/16", "1/16", "3/4"], "A",
  "Independent assortment: (3/4)(3/4) = 9/16.", {"B": "That's one dominant and one recessive.", "C": "That's both recessive.",
  "D": "That's one trait alone."},
  check="Rational(3, 4)**2")
Q("bi_503", 5, "medium", "When do homologous chromosomes separate?", ["Anaphase I of meiosis", "Anaphase II of meiosis", "Anaphase of mitosis", "Fertilization"], "A",
  "Homologs separate in meiosis I; sister chromatids separate in meiosis II.", {"B": "Sister chromatids separate then.",
  "C": "Mitosis separates sister chromatids.", "D": "Fertilization joins chromosomes."})
Q("bi_504", 5, "medium", "A color-blind man (X-linked recessive) and a woman who is not a carrier have a son. What is the chance the son is color-blind?", ["0", "1/2", "1/4", "1"], "A",
  "A son gets his X from his mother, who has two normal X's.", {"B": "The son's X comes from the mother, who has no copy.",
  "C": "The father passes only Y to sons.", "D": "The father gives sons his Y, not his X."},
  check="0")
Q("bi_505", 5, "hard", "Two genes are 10 map units apart. About what percent of offspring are recombinant?", ["10%", "50%", "1%", "90%"], "A",
  "One map unit = 1% recombination.", {"B": "50% is for unlinked genes.", "C": "10 map units means 10%.", "D": "That's the parental share."},
  check="10")

Q("bi_601", 6, "easy", "What does transcription produce?", ["mRNA from a DNA template", "Protein from mRNA", "DNA from DNA", "Amino acids from tRNA"], "A",
  "Transcription copies a gene into RNA.", {"B": "That's translation.", "C": "That's replication.", "D": "tRNA brings amino acids; it doesn't make them."})
Q("bi_602", 6, "medium", "A DNA template strand reads 3′-TAC-5′. What mRNA codon is made?", ["5′-AUG-3′", "5′-UAC-3′", "5′-ATG-3′", "5′-GUA-3′"], "A",
  "Pair each base (T→A, A→U, C→G) and run antiparallel: 5′-AUG-3′.", {"B": "That copies the template instead of pairing to it.",
  "C": "RNA uses U, not T.", "D": "That's not the complement."})
Q("bi_603", 6, "medium", "In the lac operon, what happens when lactose is present?", ["Lactose binds the repressor, so the genes are transcribed",
  "The repressor binds tighter", "Glucose is made", "The operon is deleted"], "A",
  "Allolactose changes the repressor's shape so it lets go of the operator.", {"B": "Lactose releases the repressor.",
  "C": "The genes break down lactose.", "D": "Regulation doesn't delete genes."})
Q("bi_604", 6, "medium", "A mutation changes one codon to a stop codon. What kind of mutation is this?", ["Nonsense", "Silent", "Missense", "Frameshift"], "A",
  "A nonsense mutation creates an early stop codon, cutting the protein short.", {"B": "Silent doesn't change the amino acid.",
  "C": "Missense swaps one amino acid.", "D": "Frameshift comes from insertions or deletions."})
Q("bi_605", 6, "hard", "How can one gene make several different proteins in eukaryotes?", ["Alternative splicing of exons", "Each ribosome reads it differently",
  "DNA replication errors", "The gene is translated in the nucleus"], "A",
  "Different combinations of exons can be kept in the mRNA.", {"B": "The genetic code is read the same way.",
  "C": "That's mutation, not regulation.", "D": "Translation happens in the cytoplasm."})

Q("bi_701", 7, "easy", "What does natural selection act on directly?", ["Phenotypes of individuals", "Genes in isolation",
  "Populations' averages", "Traits acquired during life"], "A",
  "Individuals with traits suited to the environment survive and reproduce more; populations evolve as a result.",
  {"B": "Selection sees traits, not hidden genes.", "C": "Populations evolve, but selection acts on individuals.",
   "D": "Acquired traits aren't inherited."})
Q("bi_702", 7, "medium", "In Hardy-Weinberg equilibrium, q² = 0.16. What is p?", ["0.6", "0.4", "0.84", "0.36"], "A",
  "q = √0.16 = 0.4, so p = 1 − 0.4 = 0.6.", {"B": "That's q.", "C": "That's 1 − q².", "D": "That's p²."},
  check="1-sqrt(0.16)")
Q("bi_703", 7, "medium", "Bat wings and human arms have the same bones arranged differently. What are they?", ["Homologous structures",
  "Analogous structures", "Vestigial structures", "Convergent traits"], "A",
  "Shared structure from a common ancestor, adapted for different uses.", {"B": "Analogous structures look alike from different ancestry.",
  "C": "Vestigial structures have lost their function.", "D": "Convergence makes analogous structures."})
Q("bi_704", 7, "medium", "A storm randomly kills most of a small population. Allele frequencies change. What is this?", ["Genetic drift (bottleneck effect)",
  "Natural selection", "Gene flow", "Mutation"], "A",
  "Survival was random, not due to traits, and it changed allele frequencies.", {"B": "Selection depends on traits.",
  "C": "No individuals moved in or out.", "D": "No new alleles were made."})
Q("bi_705", 7, "hard", "Two frog populations breed in different seasons and can't interbreed. What isolating barrier is this?", ["Temporal isolation",
  "Habitat isolation", "Mechanical isolation", "Hybrid sterility"], "A",
  "A prezygotic barrier based on timing.", {"B": "They could share a habitat.", "C": "That's about body parts fitting.",
  "D": "That's postzygotic."})

Q("bi_801", 8, "easy", "About how much energy passes from one trophic level to the next?", ["About 10%", "About 50%", "About 90%", "All of it"], "A",
  "Most energy is lost as heat; roughly 10% is stored in the next level.", {"B": "Much less moves up.",
  "C": "About 90% is lost.", "D": "Energy is lost at every step."})
Q("bi_802", 8, "medium", "Producers capture 10,000 kcal. With 10% transfer, how much reaches tertiary consumers?", ["10 kcal", "100 kcal", "1,000 kcal", "1 kcal"], "A",
  "10,000 → 1,000 (primary) → 100 (secondary) → 10 (tertiary).", {"B": "That's the secondary consumers.",
  "C": "That's the primary consumers.", "D": "That's one level too far."},
  check="10000*0.1**3")
Q("bi_803", 8, "medium", "A population grows logistically. What happens as it nears carrying capacity?", ["Its growth rate slows toward zero",
  "It grows fastest", "It crashes to zero", "It grows exponentially"], "A",
  "Limited resources slow growth as N approaches K.", {"B": "Growth is fastest at K/2.", "C": "It levels off.",
  "D": "Exponential growth has no limit."})
Q("bi_804", 8, "medium", "Clownfish shelter in anemones and keep them clean. What relationship is this?", ["Mutualism", "Commensalism", "Parasitism", "Competition"], "A",
  "Both species benefit.", {"B": "In commensalism one isn't affected.", "C": "In parasitism one is harmed.",
  "D": "Competition harms both."})
Q("bi_805", 8, "hard", "Removing a keystone predator usually does what?", ["Reduces biodiversity as some prey species take over", "Increases biodiversity",
  "Has no effect", "Adds new producers"], "A",
  "Keystone predators keep dominant prey in check; without them, those prey crowd out others.",
  {"B": "Diversity usually drops.", "C": "Keystone species have outsized effects.", "D": "It doesn't create producers."})
