"""AP Psychology (2024 course, five units)."""
from _q import maker

SUBJECT = "ap_psychology"
UNITS = {1: "Biological Bases of Behavior", 2: "Cognition", 3: "Development and Learning",
         4: "Social Psychology and Personality", 5: "Mental and Physical Health"}
QUESTIONS = []
Q = maker(QUESTIONS)

Q("ps_101", 1, "easy", "Which part of a neuron receives messages from other neurons?", ["Dendrites", "Axon", "Myelin sheath", "Terminal buttons"], "A",
  "Dendrites branch out to receive signals.", {"B": "The axon sends the signal away.", "C": "Myelin speeds conduction.",
  "D": "Terminal buttons release neurotransmitters."})
Q("ps_102", 1, "medium", "Which neurotransmitter is most linked to reward and movement?", ["Dopamine", "Serotonin", "Acetylcholine", "GABA"], "A",
  "Dopamine pathways handle reward; losing dopamine neurons causes Parkinson's movement problems.",
  {"B": "Linked to mood, sleep, appetite.", "C": "Linked to muscle action and memory.", "D": "The main inhibitory neurotransmitter."})
Q("ps_103", 1, "medium", "Damage to which brain area would most likely impair forming new long-term memories?", ["Hippocampus", "Cerebellum", "Occipital lobe", "Medulla"], "A",
  "The hippocampus helps form new explicit memories.", {"B": "Coordination and procedural learning.", "C": "Vision.",
  "D": "Heartbeat and breathing."})
Q("ps_104", 1, "medium", "Which division of the nervous system calms the body after a threat?", ["Parasympathetic", "Sympathetic", "Somatic", "Central"], "A",
  "The parasympathetic system restores rest: slower heart, digestion resumes.", {"B": "That arouses fight-or-flight.",
  "C": "That controls voluntary muscles.", "D": "That's brain and spinal cord."})
Q("ps_105", 1, "hard", "A patient can't produce fluent speech but understands it. Which area is likely damaged?", ["Broca's area", "Wernicke's area",
  "The amygdala", "The thalamus"], "A",
  "Broca's area (frontal lobe) controls speech production.", {"B": "Damage there harms comprehension.",
  "C": "Emotion, especially fear.", "D": "Relays sensory information."})
Q("ps_106", 1, "medium", "Which sleep stage has rapid eye movements and most vivid dreams?", ["REM sleep", "NREM stage 1", "NREM stage 2", "NREM stage 3"], "A",
  "REM brings an active brain and vivid dreaming with paralyzed muscles.", {"B": "Light transition sleep.",
  "C": "Sleep spindles, light sleep.", "D": "Deep, slow-wave sleep."})
Q("ps_107", 1, "hard", "You can't feel a watch on your wrist after wearing it a while. What explains this?", ["Sensory adaptation", "Selective attention only",
  "Absolute threshold", "Transduction"], "A",
  "Receptors respond less to an unchanging stimulus.", {"B": "Attention plays a part, but receptors themselves adapt.",
  "C": "That's the minimum detectable stimulus.", "D": "That's converting stimuli into neural signals."})
Q("ps_108", 1, "medium", "Twin studies show identical twins raised apart are similar in a trait. What does that suggest?", ["Genes influence the trait",
  "The environment is the only cause", "The trait is learned", "Twins share all experiences"], "A",
  "Similarity despite different environments points to heredity.", {"B": "Different environments, similar traits.",
  "C": "They didn't learn it together.", "D": "They were raised apart."})

Q("ps_201", 2, "easy", "You remember the first and last items on a list best. What is this?", ["The serial position effect", "Proactive interference",
  "Chunking", "The misinformation effect"], "A",
  "Primacy and recency together make the serial position effect.", {"B": "Old learning disrupting new.",
  "C": "Grouping items into units.", "D": "Misleading info changing memories."})
Q("ps_202", 2, "medium", "About how many items can short-term memory hold?", ["About 7, plus or minus 2", "About 20", "Unlimited", "1"], "A",
  "Miller's classic estimate is about 7 ± 2 (newer work says about 4 chunks).", {"B": "Too many.", "C": "That's long-term memory.", "D": "Too few."})
Q("ps_203", 2, "medium", "Judging how common something is by how easily examples come to mind is the:", ["Availability heuristic", "Representativeness heuristic",
  "Confirmation bias", "Framing effect"], "A",
  "Vivid, easily recalled events seem more likely.", {"B": "Judging by how well something fits a prototype.",
  "C": "Looking for evidence that supports what you believe.", "D": "Being swayed by how a choice is worded."})
Q("ps_204", 2, "medium", "Studying in short sessions over several days beats cramming. What is this?", ["The spacing effect", "The testing effect",
  "Massed practice", "Retroactive interference"], "A",
  "Spreading out practice improves long-term retention.", {"B": "That's about practicing recall.", "C": "That's cramming.",
  "D": "New learning disrupting old."})
Q("ps_205", 2, "hard", "Someone can't see a new use for a familiar object. What is this?", ["Functional fixedness", "Mental set", "Belief perseverance", "Insight"], "A",
  "Seeing objects only in their usual role blocks creative solutions.", {"B": "Sticking to a problem-solving approach that worked before.",
  "C": "Holding onto beliefs despite evidence.", "D": "A sudden realization."})
Q("ps_206", 2, "medium", "Gardner's theory says people have different kinds of intelligence. What is it called?", ["Multiple intelligences", "g factor",
  "Fluid intelligence", "Emotional intelligence"], "A",
  "Gardner proposed separate intelligences such as musical and spatial.", {"B": "Spearman's general intelligence.",
  "C": "Cattell's reasoning ability.", "D": "Managing emotions."})
Q("ps_207", 2, "hard", "A test gives consistent results each time it's taken. What property does it have?", ["Reliability", "Validity", "Standardization", "Norming"], "A",
  "Consistency is reliability.", {"B": "Validity means it measures what it claims.", "C": "Standardization means uniform procedures.",
  "D": "Norms compare scores to a group."})
Q("ps_208", 2, "medium", "Remembering better when you're in the same place you learned something is:", ["Context-dependent memory", "State-dependent memory",
  "Mood-congruent memory", "Flashbulb memory"], "A",
  "The setting acts as a retrieval cue.", {"B": "Internal state (like mood or drugs) as a cue.",
  "C": "Recalling memories that match your current mood.", "D": "Vivid memory of an emotional event."})

Q("ps_301", 3, "easy", "A dog salivates at a bell after it's been paired with food. What is the bell now?", ["Conditioned stimulus", "Unconditioned stimulus",
  "Conditioned response", "Neutral stimulus"], "A",
  "It triggers salivation only because of learning.", {"B": "The food is the US.", "C": "Salivating to the bell is the CR.",
  "D": "It was neutral before conditioning."})
Q("ps_302", 3, "medium", "Taking away a chore to increase homework completion is:", ["Negative reinforcement", "Positive reinforcement",
  "Negative punishment", "Positive punishment"], "A",
  "Removing something unpleasant to increase a behavior is negative reinforcement.", {"B": "That adds something good.",
  "C": "That removes something good to decrease behavior.", "D": "That adds something bad to decrease behavior."})
Q("ps_303", 3, "medium", "Which reinforcement schedule produces the most persistent behavior, like slot-machine play?", ["Variable ratio", "Fixed ratio",
  "Fixed interval", "Continuous"], "A",
  "Unpredictable rewards after a varying number of responses resist extinction.", {"B": "Predictable, with pauses after rewards.",
  "C": "Responding picks up near the expected time.", "D": "Extinguishes quickly."})
Q("ps_304", 3, "medium", "A child knows a hidden toy still exists. In Piaget's theory, what has she developed?", ["Object permanence", "Conservation",
  "Egocentrism", "Abstract reasoning"], "A",
  "Object permanence develops in the sensorimotor stage.", {"B": "Understanding quantity stays the same (concrete operational).",
  "C": "Seeing only one's own view.", "D": "Formal operational."})
Q("ps_305", 3, "hard", "A child copies an adult hitting a Bobo doll. What does this show?", ["Observational learning", "Classical conditioning",
  "Operant conditioning", "Imprinting"], "A",
  "Bandura showed children imitate models they watch.", {"B": "No stimulus pairing.", "C": "No direct reinforcement.",
  "D": "Imprinting is early attachment in animals."})
Q("ps_306", 3, "medium", "Infants in Ainsworth's Strange Situation who are upset when the parent leaves and comforted on return show:", ["Secure attachment",
  "Avoidant attachment", "Anxious attachment", "Disorganized attachment"], "A",
  "They use the parent as a secure base.", {"B": "They ignore the parent.", "C": "Hard to comfort.", "D": "Confused, inconsistent behavior."})
Q("ps_307", 3, "hard", "In Erikson's theory, what is the main challenge of adolescence?", ["Identity vs. role confusion", "Trust vs. mistrust",
  "Intimacy vs. isolation", "Industry vs. inferiority"], "A",
  "Teens work out who they are.", {"B": "Infancy.", "C": "Young adulthood.", "D": "School age."})
Q("ps_308", 3, "medium", "After a behavior stops being reinforced it fades, then briefly returns later. What is the return called?", ["Spontaneous recovery",
  "Extinction", "Generalization", "Discrimination"], "A",
  "A weakened response reappearing after a pause.", {"B": "That's the fading.", "C": "Responding to similar stimuli.",
  "D": "Telling stimuli apart."})

Q("ps_401", 4, "easy", "Explaining someone's lateness by their laziness rather than traffic is the:", ["Fundamental attribution error", "Self-serving bias",
  "Halo effect", "Just-world phenomenon"], "A",
  "Overweighting personality and underweighting the situation when judging others.", {"B": "Taking credit for success, blaming failure on situations.",
  "C": "One good trait coloring the whole impression.", "D": "Believing people get what they deserve."})
Q("ps_402", 4, "medium", "In Milgram's studies, what did most participants do?", ["Obeyed instructions to give what they thought were strong shocks",
  "Refused to give any shocks", "Left right away", "Shocked only when paid more"], "A",
  "About 65% went to the maximum, showing the power of authority.", {"B": "Most continued.", "C": "Most stayed.",
  "D": "Pay wasn't the factor studied."})
Q("ps_403", 4, "medium", "People are less likely to help when many others are around. What is this?", ["The bystander effect", "Social loafing",
  "Groupthink", "Deindividuation"], "A",
  "Responsibility feels spread out across the crowd.", {"B": "Less effort in group tasks.",
  "C": "Group harmony overriding judgment.", "D": "Losing self-awareness in groups."})
Q("ps_404", 4, "medium", "Feeling tension when your actions conflict with your beliefs is:", ["Cognitive dissonance", "Conformity", "Attribution", "Stereotype threat"], "A",
  "People reduce the tension by changing beliefs or behavior.", {"B": "Matching group behavior.",
  "C": "Explaining causes of behavior.", "D": "Worry about confirming a stereotype."})
Q("ps_405", 4, "hard", "Which Big Five trait describes being organized and dependable?", ["Conscientiousness", "Openness", "Agreeableness", "Neuroticism"], "A",
  "Conscientiousness covers organization, self-discipline, and reliability.", {"B": "Curiosity and imagination.",
  "C": "Warmth and cooperation.", "D": "Emotional instability."})
Q("ps_406", 4, "medium", "Agreeing to a big request after first agreeing to a small one is the:", ["Foot-in-the-door technique", "Door-in-the-face technique",
  "Mere exposure effect", "Reciprocity norm"], "A",
  "Small yes first makes a bigger yes more likely.", {"B": "Starts with a big request that's refused.", "C": "Liking things you see often.",
  "D": "Returning favors."})
Q("ps_407", 4, "hard", "In Asch's line studies, what increased conformity?", ["A unanimous group giving the wrong answer", "Answering privately",
  "Having one ally who disagreed", "Easier questions alone"], "A",
  "Unanimity created strong pressure; one dissenter sharply reduced it.", {"B": "Private answers reduce conformity.",
  "C": "An ally reduced conformity.", "D": "The lines were already easy."})
Q("ps_408", 4, "medium", "Freud's part of personality that follows the pleasure principle is the:", ["Id", "Ego", "Superego", "Preconscious"], "A",
  "The id wants immediate gratification.", {"B": "The ego follows the reality principle.", "C": "The superego is conscience.",
  "D": "That's a level of awareness."})

Q("ps_501", 5, "easy", "Which therapy focuses on changing negative thought patterns?", ["Cognitive therapy", "Psychoanalysis", "Systematic desensitization",
  "Humanistic therapy"], "A",
  "Cognitive therapy teaches people to notice and challenge distorted thinking.", {"B": "Explores unconscious conflicts.",
  "C": "Gradual exposure while relaxed.", "D": "Client-centered growth."})
Q("ps_502", 5, "medium", "Which disorder involves alternating episodes of depression and mania?", ["Bipolar disorder", "Major depressive disorder",
  "Generalized anxiety disorder", "Schizophrenia"], "A",
  "Bipolar I and II involve mood swings between highs and lows.", {"B": "Depression without mania.", "C": "Persistent worry.",
  "D": "Psychosis, not mood cycling."})
Q("ps_503", 5, "medium", "In Selye's general adaptation syndrome, what is the first stage?", ["Alarm", "Resistance", "Exhaustion", "Recovery"], "A",
  "Alarm (sympathetic arousal), then resistance, then exhaustion.", {"B": "Second.", "C": "Third.", "D": "Not a stage of the model."})
Q("ps_504", 5, "medium", "Hallucinations and delusions are called positive symptoms of schizophrenia because they:", ["Add behaviors that aren't normally present",
  "Are helpful", "Are mild", "Reduce emotion"], "A",
  "'Positive' means added, not good.", {"B": "Not good.", "C": "Not mild.", "D": "That's a negative symptom (flat affect)."})
Q("ps_505", 5, "hard", "A therapist slowly exposes a patient to spiders while the patient stays relaxed. What is this?", ["Systematic desensitization",
  "Aversive conditioning", "Free association", "Flooding"], "A",
  "Pairing relaxation with a graded fear hierarchy.", {"B": "Pairs an unwanted behavior with discomfort.",
  "C": "Psychoanalytic technique.", "D": "Intense exposure all at once."})
Q("ps_506", 5, "medium", "Which is an example of problem-focused coping with test stress?", ["Studying for the test that's causing stress",
  "Talking to a friend to feel better", "Going for a run to relax", "Ignoring the problem"], "A",
  "Problem-focused coping changes the stressor itself.", {"B": "Emotion-focused.", "C": "Emotion-focused.", "D": "Avoidance."})
Q("ps_507", 5, "hard", "Which class of medication is commonly used to treat depression?", ["SSRIs", "Antipsychotics", "Benzodiazepines only", "Stimulants"], "A",
  "Selective serotonin reuptake inhibitors are common antidepressants.", {"B": "Used mainly for psychosis.",
  "C": "Mainly for anxiety; not first-line for depression.", "D": "Mainly for ADHD."})
Q("ps_508", 5, "medium", "Lasting distress after a traumatic event, with flashbacks and avoidance, describes:", ["PTSD", "OCD", "Specific phobia", "Panic disorder"], "A",
  "Post-traumatic stress disorder.", {"B": "Obsessions and compulsions.", "C": "Fear of a specific object.", "D": "Unexpected panic attacks."})
