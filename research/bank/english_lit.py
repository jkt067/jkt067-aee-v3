"""AP English Literature and Composition. Units follow the course's big ideas.
Every quoted excerpt is from a work published before 1929 (public domain in the US)."""
from _q import maker

SUBJECT = "ap_english_literature"
UNITS = {1: "Character", 2: "Setting", 3: "Structure", 4: "Narration", 5: "Figurative Language"}
QUESTIONS = []
Q = maker(QUESTIONS)

Q("lt_101", 1, "easy", "In Dickens's A Christmas Carol (1843), Scrooge changes from cold and greedy to generous. What kind of character is he?",
  ["Dynamic", "Static", "Flat", "A foil"], "A",
  "A dynamic character changes in an important way.",
  {"B": "Static characters stay the same.", "C": "Flat characters have one simple trait.", "D": "A foil contrasts another character; Scrooge is the one who changes."})
Q("lt_102", 1, "medium", "In Hamlet, Laertes rushes to avenge his father while Hamlet hesitates. What is Laertes's role?", ["A foil to Hamlet",
  "The narrator", "The antagonist only", "A static minor character with no purpose"], "A",
  "A foil's contrast highlights the main character's traits.",
  {"B": "Plays have no narrator.", "C": "Claudius is the main antagonist.", "D": "His contrast with Hamlet gives him a clear purpose."})
Q("lt_103", 1, "medium", "Gatsby throws huge parties he barely attends, hoping Daisy will appear. What does this suggest about him?",
  ["His wealth serves his longing for Daisy", "He loves large crowds", "He wants to become a politician", "He is trying to hide from Daisy"], "A",
  "The parties are a means to reach her, not an end.",
  {"B": "He barely attends them.", "C": "Nothing points to politics.", "D": "He hopes she'll come."})
Q("lt_104", 1, "hard", "In Chopin's \"The Story of an Hour\" (1894), Mrs. Mallard grieves, then whispers 'free, free, free!' What does this reveal?",
  ["Her marriage restricted her more than she had admitted", "She never loved anyone", "She is pretending to be sad for money",
   "She has misheard the news"], "A",
  "Her private joy shows a complex inner life the people around her don't see.",
  {"B": "The story says she had loved him, sometimes.", "C": "Money isn't her motive.", "D": "She understands the news."})
Q("lt_105", 1, "medium", "What does indirect characterization rely on?", ["Showing a character's traits through actions, speech, and thoughts",
  "The narrator stating traits directly", "The book's title", "The setting alone"], "A",
  "Readers infer traits from what characters do and say.",
  {"B": "That's direct characterization.", "C": "Titles don't characterize people.", "D": "Setting can help, but it isn't the method."})
Q("lt_106", 1, "medium", "Macbeth kills the king, then sees a ghost and can't sleep. What do these details show?", ["His guilt is overwhelming him",
  "He feels no remorse", "He is becoming kinder", "He has forgotten the murder"], "A",
  "Visions and sleeplessness are signs of a tormented conscience.",
  {"B": "His torment shows remorse.", "C": "He grows more violent, not kinder.", "D": "He's haunted by it."})
Q("lt_107", 1, "hard", "Victor Frankenstein abandons the creature he made. How does this complicate who the 'monster' is?",
  ["Victor's neglect makes him partly responsible for the creature's cruelty", "It proves the creature was born evil",
   "It shows Victor is the hero without fault", "It has no effect on the reader's view"], "A",
  "Shelley invites readers to weigh the creator's failure against the creature's crimes.",
  {"B": "The creature begins gentle and is shaped by rejection.", "C": "Victor's choices cause harm.", "D": "It's central to the novel's question."})
Q("lt_108", 1, "medium", "A character wants to leave home but feels bound to care for her family. What is this?", ["Internal conflict", "External conflict with nature",
  "Comic relief", "A flashback"], "A",
  "The struggle is inside her, between two desires.",
  {"B": "No fight with natural forces.", "C": "Nothing here is comic.", "D": "No shift back in time."})

Q("lt_201", 2, "easy", "Poe's \"The Fall of the House of Usher\" (1839) describes a crumbling, gloomy mansion beside a dark lake. What does the setting mainly create?",
  ["A mood of dread and decay", "A cheerful tone", "A sense of adventure", "A comic mood"], "A",
  "The decaying house mirrors the decaying family.",
  {"B": "The details are gloomy.", "C": "It's oppressive, not adventurous.", "D": "Nothing is played for laughs."})
Q("lt_202", 2, "medium", "In The Great Gatsby (1925), the 'valley of ashes' lies between wealthy West Egg and New York. What does it suggest?",
  ["The moral and social decay behind the era's wealth", "The beauty of industry", "A place of hope and new beginnings", "Nothing; it's just a location"], "A",
  "The gray wasteland exposes what the glittering parties hide.",
  {"B": "It's bleak, not beautiful.", "C": "It's a place of despair.", "D": "Fitzgerald loads it with meaning."})
Q("lt_203", 2, "medium", "In \"The Yellow Wallpaper\" (1892), the narrator is confined to a room with barred windows. How does the setting work?",
  ["It reflects her lack of freedom and growing mental strain", "It shows she is on a relaxing vacation",
   "It proves she is a prisoner of war", "It has no link to her state of mind"], "A",
  "The room becomes a symbol of her restricted life.",
  {"B": "The confinement is oppressive.", "C": "She's confined for a 'rest cure', not war.", "D": "The setting and her mind are closely tied."})
Q("lt_204", 2, "hard", "In Wuthering Heights (1847), the wild moors surround Heathcliff and Catherine. What do they often represent?",
  ["Untamed passion and freedom from social rules", "Calm and order", "City life", "Wealth and polish"], "A",
  "The moors contrast with the refined Thrushcross Grange.",
  {"B": "The moors are wild.", "C": "They're rural.", "D": "That fits the Grange, not the moors."})
Q("lt_205", 2, "medium", "A story is set during a long, cold winter as a family runs out of food. How might the setting function?", ["As a source of conflict the characters must face",
  "As a sign of comedy", "As a happy background", "As irrelevant detail"], "A",
  "A harsh setting can be an antagonist itself.",
  {"B": "Starving in winter isn't comic.", "C": "It's threatening.", "D": "It drives the story."})
Q("lt_206", 2, "medium", "Why might an author set a story during a historical event like the Civil War?", ["To show how large forces shape characters' lives",
  "To avoid describing anything", "Because history can't affect characters", "Only to list dates"], "A",
  "Historical setting supplies pressures, values, and conflicts.",
  {"B": "Historical settings need detail.", "C": "History often drives character choices.", "D": "It's more than dates."})
Q("lt_207", 2, "hard", "In Joyce's \"Araby\" (1914), the boy reaches the bazaar as it is closing and dark. How does this setting shape the ending?",
  ["The darkness mirrors his disappointment and painful realization", "It makes the ending joyful", "It shows the bazaar was a dream",
   "It has no connection to his feelings"], "A",
  "The dimmed hall matches his sense of being 'driven and derided by vanity.'",
  {"B": "The ending is bitter.", "C": "The bazaar is real.", "D": "Setting and feeling line up closely."})
Q("lt_208", 2, "easy", "What does 'setting' include?", ["Time, place, and social environment", "Only the country", "Only the season", "Only the characters"], "A",
  "Setting covers when, where, and the world's customs.",
  {"B": "Too narrow.", "C": "Too narrow.", "D": "Characters aren't setting."})

Q("lt_301", 3, "easy", "How many lines does a sonnet have?", ["14", "12", "19", "10"], "A",
  "Sonnets have 14 lines.", {"B": "That's not a standard sonnet.", "C": "That's a villanelle.", "D": "That's not a standard sonnet."},
  check="14")
Q("lt_302", 3, "medium", "In a Shakespearean sonnet, what usually happens in the final couplet?", ["It turns, sums up, or resolves the poem's argument",
  "It introduces new characters", "It repeats the first line exactly", "It changes language"], "A",
  "The rhyming couplet often delivers a twist or conclusion.",
  {"B": "Sonnets don't introduce characters that way.", "C": "That's a villanelle feature.", "D": "Unrelated."})
Q("lt_303", 3, "medium", "Dickens begins A Tale of Two Cities: 'It was the best of times, it was the worst of times.' What structure is this?",
  ["Parallel structure with contrasting ideas", "A flashback", "A rhetorical question", "Free verse"], "A",
  "Matching grammar sets opposites side by side.",
  {"B": "It doesn't move back in time.", "C": "It's a statement.", "D": "This is prose, not verse."})
Q("lt_304", 3, "hard", "Frankenstein (1818) opens with letters from Captain Walton, who then hears Victor's story. What structure is this?",
  ["A frame narrative", "In medias res only", "A sonnet sequence", "Stream of consciousness"], "A",
  "An outer story contains the main story.",
  {"B": "It begins with Walton, not mid-action of Victor's tale.", "C": "It's a novel.", "D": "Not this technique."})
Q("lt_305", 3, "medium", "A story starts in the middle of a battle, then explains how it began. What technique is this?", ["In medias res", "Chronological order",
  "Epistolary form", "A sonnet"], "A",
  "Starting 'in the middle of things' grabs attention.",
  {"B": "It doesn't start at the beginning.", "C": "That's a story told in letters.", "D": "A sonnet is a poem."})
Q("lt_306", 3, "medium", "Dracula (1897) is told through letters, diaries, and newspaper clippings. What form is this?", ["Epistolary", "Frame narrative only",
  "Drama", "Free verse"], "A",
  "Epistolary novels are built from documents.",
  {"B": "It's made of many documents.", "C": "It's a novel, not a play.", "D": "It's prose."})
Q("lt_307", 3, "hard", "In Shakespeare's Sonnet 130, 'My mistress' eyes are nothing like the sun,' the speaker lists ways his love falls short of ideals, then ends by calling his love 'rare.' What does the structure do?",
  ["It mocks exaggerated love poetry, then affirms real love", "It insults the beloved throughout", "It praises the sun",
   "It has no turn"], "A",
  "The final couplet flips the catalog of 'flaws' into sincere praise.",
  {"B": "The couplet reverses that.", "C": "The sun is a comparison he rejects.", "D": "The couplet is the turn."})
Q("lt_308", 3, "medium", "A poem has no regular rhyme or meter. What is it written in?", ["Free verse", "Blank verse", "A sonnet", "Heroic couplets"], "A",
  "Free verse follows natural speech rhythms.",
  {"B": "Blank verse has meter (iambic pentameter) without rhyme.", "C": "Sonnets have set rhyme and meter.",
   "D": "Those are rhymed pairs in meter."})

Q("lt_401", 4, "easy", "Moby-Dick (1851) begins, 'Call me Ishmael.' What point of view is this?", ["First person", "Second person", "Third-person omniscient", "Third-person limited"], "A",
  "The narrator speaks as 'I'.",
  {"B": "Second person uses 'you' as the main character.", "C": "Omniscient uses 'he/she' and knows all.", "D": "Limited uses 'he/she' for one character."})
Q("lt_402", 4, "medium", "Poe's narrator in \"The Tell-Tale Heart\" insists he isn't mad while describing a murder. What kind of narrator is he?",
  ["Unreliable", "Omniscient", "Objective", "Reliable"], "A",
  "His claims clash with his actions, so readers doubt him.",
  {"B": "He sees only his own warped view.", "C": "He's highly emotional, not detached.", "D": "His account can't be trusted."})
Q("lt_403", 4, "medium", "Pride and Prejudice begins: 'It is a truth universally acknowledged, that a single man in possession of a good fortune, must be in want of a wife.' What is the tone?",
  ["Ironic", "Tragic", "Furious", "Neutral and scientific"], "A",
  "It's really the families who want rich husbands for their daughters.",
  {"B": "It's witty.", "C": "It's playful.", "D": "It mocks a social assumption."})
Q("lt_404", 4, "medium", "A narrator knows every character's thoughts. What point of view is this?", ["Third-person omniscient", "Third-person limited", "First person", "Second person"], "A",
  "Omniscient narrators move freely among minds.",
  {"B": "Limited follows one character's mind.", "C": "First person is one 'I'.", "D": "Second person uses 'you'."})
Q("lt_405", 4, "hard", "In Romeo and Juliet, the audience knows Juliet is alive but Romeo thinks she's dead. What is this?", ["Dramatic irony", "Verbal irony",
  "Situational irony only", "Foreshadowing"], "A",
  "The audience knows something a character doesn't.",
  {"B": "That's saying the opposite of what you mean.", "C": "That's an outcome opposite expectation; here the key is the audience's knowledge.",
   "D": "That hints at future events."})
Q("lt_406", 4, "medium", "Huckleberry Finn (1884) is told in Huck's own dialect. What is an effect of this?", ["Readers see events through a young, uneducated boy's eyes",
  "It makes the novel a scientific report", "It hides who the narrator is", "It removes all humor"], "A",
  "Huck's voice shapes what he notices and misses, creating irony.",
  {"B": "It's a personal voice.", "C": "We know it's Huck.", "D": "His voice adds humor."})
Q("lt_407", 4, "hard", "Chopin's \"The Story of an Hour\" ends saying Mrs. Mallard died 'of the joy that kills.' Why is this ironic?",
  ["She actually died of shock at losing her new freedom, not joy", "She was truly joyful to see her husband", "The doctors were right",
   "There is no irony"], "A",
  "Readers know what the doctors don't: her joy was in being free.",
  {"B": "The story suggests the opposite.", "C": "Their reading is the irony.", "D": "The ending is famously ironic."})
Q("lt_408", 4, "medium", "Who is the speaker of a poem?", ["The voice in the poem, which may differ from the poet", "Always the poet",
  "The reader", "The publisher"], "A",
  "Poets often write in voices not their own.",
  {"B": "The speaker can be a persona.", "C": "The reader listens.", "D": "Unrelated."})

Q("lt_501", 5, "easy", "Wordsworth writes 'I wandered lonely as a cloud.' What device is this?", ["Simile", "Metaphor", "Personification", "Alliteration"], "A",
  "It compares using 'as'.",
  {"B": "A metaphor makes the comparison without 'like' or 'as'.", "C": "He isn't giving the cloud human traits.",
   "D": "No repeated starting sounds."})
Q("lt_502", 5, "medium", "Romeo says, 'It is the east, and Juliet is the sun.' What device is this?", ["Metaphor", "Simile", "Hyperbole only", "Onomatopoeia"], "A",
  "He calls her the sun directly, without 'like' or 'as'.",
  {"B": "There's no 'like' or 'as'.", "C": "The key device is the direct comparison.", "D": "No sound words."})
Q("lt_503", 5, "medium", "Dickinson writes, 'Because I could not stop for Death – / He kindly stopped for me –'. What device is this?", ["Personification", "Simile",
  "Onomatopoeia", "Hyperbole"], "A",
  "Death is a polite gentleman caller.",
  {"B": "No 'like' or 'as'.", "C": "No sound words.", "D": "No exaggeration."})
Q("lt_504", 5, "hard", "In Fitzgerald's The Great Gatsby, the green light at the end of Daisy's dock most often symbolizes:", ["Gatsby's hopes and longing for an unreachable dream",
  "Danger and warning", "A traffic signal", "Daisy's wealth only"], "A",
  "He reaches toward it like the dream itself.",
  {"B": "Green here suggests hope.", "C": "It's literal but symbolic.", "D": "It means more than money."})
Q("lt_505", 5, "medium", "Macbeth calls life 'a walking shadow, a poor player / That struts and frets his hour upon the stage.' What does the metaphor suggest?",
  ["Life is brief and meaningless", "Life is joyful", "Acting is a good career", "Shadows are frightening"], "A",
  "An actor's short, empty performance stands for life.",
  {"B": "His tone is despairing.", "C": "The stage is a metaphor.", "D": "The point is brevity and emptiness."})
Q("lt_506", 5, "medium", "In Frost's \"The Road Not Taken\" (1916), what do the two roads represent?", ["Choices in life", "Actual highways",
  "Two seasons", "Two countries"], "A",
  "The fork stands for decisions and their consequences.",
  {"B": "They're symbolic.", "C": "Not seasons.", "D": "Not countries."})
Q("lt_507", 5, "hard", "Shelley's \"Ozymandias\" (1818) shows a ruined statue reading 'Look on my Works, ye Mighty, and despair!' surrounded by empty sand. What is the irony?",
  ["The boastful king's works have vanished", "The king's empire still stands", "The statue is new", "There is no irony"], "A",
  "The boast now points to nothing, mocking human pride.",
  {"B": "Only ruins and sand remain.", "C": "It's broken and ancient.", "D": "The gap between boast and ruin is the irony."})
Q("lt_508", 5, "medium", "Dickinson's \"'Hope' is the thing with feathers\" treats hope as a bird throughout the poem. What is this?", ["An extended metaphor",
  "A single simile", "Onomatopoeia", "An allusion"], "A",
  "The comparison is developed across the whole poem.",
  {"B": "There's no 'like' or 'as'.", "C": "No sound words.", "D": "It doesn't reference another text."})
