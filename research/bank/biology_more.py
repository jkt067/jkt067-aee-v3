"""AP Biology, questions 6–8 per unit."""
from _q import maker

SUBJECT = "ap_biology"
QUESTIONS = []
Q = maker(QUESTIONS)

Q("bi_106", 1, "medium", "Why can carbon form so many different molecules?", ["It forms four covalent bonds, making chains, rings, and branches",
  "It forms ionic bonds easily", "It is the most common element on Earth", "It has no electrons to share"], "A",
  "Four bonding sites let carbon build complex, varied skeletons.",
  {"B": "Carbon mostly forms covalent bonds.", "C": "Oxygen and silicon are more common in Earth's crust.", "D": "Carbon shares four electrons."})
Q("bi_107", 1, "medium", "How are polymers like starch broken into monomers?", ["Hydrolysis, which adds water", "Dehydration synthesis, which removes water",
  "Photosynthesis", "Replication"], "A",
  "Water is added across the bond to split it.", {"B": "That builds polymers.", "C": "That makes sugar from CO₂.", "D": "That copies DNA."})
Q("bi_108", 1, "hard", "An enzyme is heated until it stops working. What changed?", ["Its 3D shape, though its amino acid sequence is the same",
  "Its amino acid sequence", "Its DNA", "Nothing; it just slowed down"], "A",
  "Denaturing breaks the bonds that hold the folded shape; peptide bonds stay intact.",
  {"B": "Heat doesn't break peptide bonds at these temperatures.", "C": "The enzyme has no DNA.", "D": "Its active site lost its shape."})

Q("bi_206", 2, "medium", "Which organelle makes proteins that will be secreted from the cell?", ["Rough endoplasmic reticulum", "Smooth endoplasmic reticulum",
  "Lysosome", "Free ribosomes in the cytoplasm"], "A",
  "Ribosomes on the rough ER feed new proteins into it for shipping out.",
  {"B": "Smooth ER makes lipids and detoxifies.", "C": "Lysosomes digest materials.", "D": "Free ribosomes make proteins used inside the cell."})
Q("bi_207", 2, "medium", "What do prokaryotic cells lack?", ["A nucleus and membrane-bound organelles", "Ribosomes", "DNA", "A cell membrane"], "A",
  "Their DNA sits in a nucleoid region, not a nucleus.",
  {"B": "All cells have ribosomes.", "C": "All cells have DNA.", "D": "All cells have a membrane."})
Q("bi_208", 2, "hard", "What do aquaporins do?", ["Let water cross the membrane faster by facilitated diffusion", "Pump water using ATP",
  "Block water from entering", "Carry glucose into the cell"], "A",
  "They are channel proteins for water; no energy is used.",
  {"B": "Water moves passively through them.", "C": "They let water through.", "D": "Glucose uses other transporters."})

Q("bi_306", 3, "medium", "Where does glycolysis happen, and what is its net ATP yield?", ["In the cytoplasm; 2 ATP", "In the mitochondria; 36 ATP",
  "In the chloroplast; 2 ATP", "In the nucleus; 4 ATP"], "A",
  "Glucose splits into two pyruvates in the cytoplasm, netting 2 ATP.",
  {"B": "That's closer to all of respiration.", "C": "Glycolysis isn't in chloroplasts.", "D": "It uses 2 and makes 4, netting 2, in the cytoplasm."})
Q("bi_307", 3, "medium", "What is the main job of fermentation?", ["Regenerating NAD⁺ so glycolysis can continue", "Making lots of ATP",
  "Making oxygen", "Running the electron transport chain"], "A",
  "Without oxygen, cells recycle NAD⁺ so glycolysis keeps making 2 ATP.",
  {"B": "Fermentation itself makes no extra ATP.", "C": "Fermentation doesn't make O₂.", "D": "That needs oxygen."})
Q("bi_308", 3, "hard", "Where does the oxygen released in photosynthesis come from?", ["Water", "Carbon dioxide", "Glucose", "ATP"], "A",
  "Photosystem II splits water, releasing O₂.",
  {"B": "CO₂'s oxygen ends up in sugar.", "C": "Glucose is a product.", "D": "ATP doesn't release O₂."})

Q("bi_406", 4, "medium", "Which proteins drive a cell through the cell cycle checkpoints?", ["Cyclins and cyclin-dependent kinases (CDKs)",
  "Hemoglobin and myosin", "Ribosomes", "Phospholipids"], "A",
  "Cyclin levels rise and fall, switching CDKs on to push the cycle forward.",
  {"B": "Those carry oxygen and move muscles.", "C": "Ribosomes make proteins.", "D": "Phospholipids form membranes."})
Q("bi_407", 4, "medium", "What is apoptosis?", ["Programmed cell death", "Uncontrolled cell division", "Cell signaling with hormones", "DNA replication"], "A",
  "Cells destroy themselves in an orderly way, as when fingers separate in an embryo.",
  {"B": "That's cancer.", "C": "That's endocrine signaling.", "D": "That's copying DNA."})
Q("bi_408", 4, "hard", "A receptor is mutated so it stays active even without its signal. What happens?", ["The cell keeps responding as if the signal were always there",
  "The cell never responds", "The signal molecule is destroyed", "The cell makes more receptors"], "A",
  "A stuck-on receptor keeps the pathway running, a common cause of cancer.",
  {"B": "It's stuck on, not off.", "C": "The receptor's state changed, not the signal.", "D": "That's not the direct effect."})

Q("bi_506", 5, "medium", "Chromosomes fail to separate in meiosis. What can result?", ["Gametes with too many or too few chromosomes (aneuploidy)",
  "Identical twins", "Crossing over", "A point mutation"], "A",
  "Nondisjunction can cause conditions like trisomy 21.",
  {"B": "Twins come from an early embryo splitting.", "C": "Crossing over is normal exchange.", "D": "That changes one base, not chromosome number."})
Q("bi_507", 5, "medium", "A red flower crossed with a white one gives pink offspring. What is this?", ["Incomplete dominance", "Codominance",
  "Complete dominance", "Sex linkage"], "A",
  "Neither allele fully masks the other, so the trait blends.",
  {"B": "Codominance shows both traits fully, like red and white patches.", "C": "Then the offspring would match one parent.",
   "D": "Unrelated to sex chromosomes."})
Q("bi_508", 5, "hard", "A purple-flowered plant could be PP or Pp. Which cross tells you?", ["Cross it with a white (pp) plant",
  "Cross it with another purple plant", "Let it self-pollinate once only", "Cross it with a PP plant"], "A",
  "In a test cross, any white offspring means the parent was Pp.",
  {"B": "Purple offspring don't reveal hidden p alleles clearly.", "C": "That can work but is slower and less clear.",
   "D": "All offspring would be purple either way."})

Q("bi_606", 6, "medium", "Why is DNA replication called semiconservative?", ["Each new DNA has one old strand and one new strand",
  "Half the genes are copied", "Only one strand is copied", "The old DNA is destroyed"], "A",
  "Meselson and Stahl showed each daughter molecule keeps one parent strand.",
  {"B": "The whole molecule is copied.", "C": "Both strands serve as templates.", "D": "The old strands are kept."})
Q("bi_607", 6, "medium", "A base change doesn't change the amino acid. Why?", ["Several codons code for the same amino acid",
  "Base changes never matter", "Ribosomes fix the mistake", "tRNA ignores the codon"], "A",
  "The genetic code is redundant, so some mutations are silent.",
  {"B": "Many base changes do matter.", "C": "Ribosomes don't repair codons.", "D": "tRNA pairs with the codon."})
Q("bi_608", 6, "hard", "In gel electrophoresis, what separates DNA fragments?", ["Their size", "Their color", "Their charge sign", "Their sequence directly"], "A",
  "All DNA is negative, so it moves toward the positive end; smaller pieces move farther.",
  {"B": "DNA is stained; color isn't how it separates.", "C": "All DNA fragments carry the same sign of charge.",
   "D": "Fragments are sorted by length, not read."})

Q("bi_706", 7, "medium", "On a phylogenetic tree, what do two species sharing a recent branch point have?", ["A more recent common ancestor",
  "No shared ancestor", "Identical DNA", "The same habitat"], "A",
  "Branch points are common ancestors; closer ones mean closer relatives.",
  {"B": "All life shares ancestors.", "C": "Related species still differ.", "D": "Trees show ancestry, not habitat."})
Q("bi_707", 7, "medium", "Which is a condition for Hardy-Weinberg equilibrium?", ["No natural selection", "Small population size",
  "Lots of migration", "Frequent mutation"], "A",
  "No selection, large population, no migration, no mutation, random mating.",
  {"B": "A large population is needed.", "C": "There must be no gene flow.", "D": "There must be no mutation."})
Q("bi_708", 7, "hard", "In Hardy-Weinberg equilibrium, p = 0.7. What fraction of the population is heterozygous?", ["0.42", "0.21", "0.49", "0.09"], "A",
  "q = 0.3; 2pq = 2(0.7)(0.3) = 0.42.", {"B": "Multiply pq by 2.", "C": "That's p².", "D": "That's q²."},
  check="2*0.7*0.3")

Q("bi_806", 8, "medium", "What are often the first organisms on bare rock in primary succession?", ["Lichens and mosses", "Tall trees", "Large mammals", "Grasses on deep soil"], "A",
  "Pioneer species break down rock and start forming soil.",
  {"B": "Trees need soil first.", "C": "Animals arrive later.", "D": "There's no soil yet."})
Q("bi_807", 8, "medium", "Which limiting factor is density-dependent?", ["Disease spreading through a crowded population", "A hurricane",
  "A volcanic eruption", "A sudden frost"], "A",
  "Its effect grows as the population gets denser.",
  {"B": "Hits regardless of density.", "C": "Hits regardless of density.", "D": "Hits regardless of density."})
Q("bi_808", 8, "hard", "A population of 500 grows exponentially with r = 0.1 per year. What is its growth rate right now?", ["50 per year", "5,000 per year", "0.1 per year", "550 per year"], "A",
  "dN/dt = rN = 0.1 × 500 = 50.", {"B": "That divides N by r.", "C": "That's r alone.", "D": "That's the size after a year, not the rate."})
