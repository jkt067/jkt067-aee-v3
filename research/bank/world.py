"""AP World History: Modern (1200–present). Wrong choices are real states, people, or events from nearby periods."""
from _q import maker

SUBJECT = "ap_world_history"
UNITS = {1: "The Global Tapestry (1200–1450)", 2: "Networks of Exchange (1200–1450)", 3: "Land-Based Empires (1450–1750)",
         4: "Transoceanic Interconnections (1450–1750)", 5: "Revolutions (1750–1900)", 6: "Consequences of Industrialization (1750–1900)",
         7: "Global Conflict (1900–present)", 8: "Cold War and Decolonization (1900–present)", 9: "Globalization (1900–present)"}
QUESTIONS = []
Q = maker(QUESTIONS)

Q("wh_101", 1, "easy", "Which Chinese dynasty ruled around 1200 and expanded the civil service exam system?", ["Song", "Qing", "Han", "Ming"], "A",
  "The Song (960–1279) used exams based on Confucian learning to staff the bureaucracy.",
  {"B": "The Qing ruled from 1644.", "C": "The Han ended in 220 CE.", "D": "The Ming began in 1368."})
Q("wh_102", 1, "medium", "What made Mali rich in the 1300s?", ["Control of trans-Saharan gold and salt trade", "Exporting silk and porcelain",
  "The Atlantic slave trade", "Spice trade in the Indian Ocean"], "A",
  "Mansa Musa's famous wealth came from West African gold.",
  {"B": "Silk and porcelain were Chinese exports.", "C": "The Atlantic slave trade grew after 1450.",
   "D": "Spices came mainly from South and Southeast Asia."})
Q("wh_103", 1, "medium", "Neo-Confucianism blended Confucian thought with ideas from:", ["Buddhism and Daoism", "Islam", "Christianity", "Zoroastrianism"], "A",
  "Song scholars added Buddhist and Daoist ideas about the universe to Confucian ethics.",
  {"B": "Islam spread in western China but didn't shape Neo-Confucianism.", "C": "Christianity had little role in Song China.",
   "D": "Zoroastrianism was a Persian religion."})
Q("wh_104", 1, "medium", "How did the Aztec Empire get resources from conquered peoples?", ["By demanding tribute", "Through the mit'a labor system",
  "By taxing trade with Europeans", "Through a shared coin currency"], "A",
  "Subject city-states sent goods and captives to Tenochtitlan.",
  {"B": "The mit'a was the Inca labor system.", "C": "The Aztecs had no contact with Europeans until 1519.",
   "D": "The Aztecs had no coins; they used cacao beans and cloth in trade."})
Q("wh_105", 1, "hard", "What was the Delhi Sultanate?", ["A Muslim state ruling much of northern India from 1206", "A Hindu empire in southern India",
  "A Mongol khanate in Persia", "The Mughal Empire's capital"], "A",
  "It brought Islamic rule and culture to northern India.",
  {"B": "That's Vijayanagara.", "C": "That's the Ilkhanate.", "D": "The Mughals came later, from 1526."})

Q("wh_201", 2, "easy", "What did the Mongol Empire do to trade across Eurasia?", ["Made Silk Road trade safer and busier", "Shut down land routes to force sea trade",
  "Banned foreign merchants", "Shifted trade to the Atlantic"], "A",
  "The Pax Mongolica protected routes across a huge empire.",
  {"B": "The Mongols encouraged overland trade.", "C": "They welcomed merchants like Marco Polo.",
   "D": "Atlantic trade grew after 1450 with European ships."})
Q("wh_202", 2, "medium", "What made large-scale Indian Ocean trade possible?", ["Knowledge of monsoon wind patterns", "Steam-powered ships",
  "The Suez Canal", "European naval control"], "A",
  "Sailors timed voyages to the seasonal winds.",
  {"B": "Steamships came in the 1800s.", "C": "The canal opened in 1869.", "D": "Europeans arrived around 1500; the trade was much older."})
Q("wh_203", 2, "medium", "How did the Black Death spread across Afro-Eurasia in the 1300s?", ["Along trade routes", "Through Atlantic voyages",
  "Mainly through wars between Christians and Muslims", "Only within China"], "A",
  "Caravans and ships carried infected rats and fleas.",
  {"B": "Atlantic voyages came over a century later.", "C": "Trade, not crusades, spread it most.",
   "D": "It spread from Central Asia to China, the Middle East, and Europe."})
Q("wh_204", 2, "medium", "Who traveled across Afro-Eurasia in the 1300s and wrote about the Islamic world?", ["Ibn Battuta", "Marco Polo", "Zheng He", "Christopher Columbus"], "A",
  "He visited much of the Muslim world, from West Africa to China.",
  {"B": "Marco Polo traveled to China in the late 1200s.", "C": "Zheng He led Chinese fleets in the early 1400s.",
   "D": "Columbus sailed to the Americas in 1492."})
Q("wh_205", 2, "hard", "Why did Swahili city-states on the East African coast grow wealthy?", ["Trade with Arab, Persian, and Indian merchants",
  "Control of trans-Saharan gold routes", "Conquest of inland kingdoms", "Exporting silver to China"], "A",
  "Indian Ocean trade made ports like Kilwa rich.",
  {"B": "That's West Africa (Mali, Ghana).", "C": "Their wealth came from trade, not conquest.",
   "D": "Silver to China came from the Americas, later."})

Q("wh_301", 3, "easy", "Which empire captured Constantinople in 1453?", ["Ottoman", "Mughal", "Safavid", "Mongol"], "A",
  "Mehmed II took the city and made it the Ottoman capital.",
  {"B": "The Mughals ruled India.", "C": "The Safavids ruled Persia.", "D": "The Mongols never took Constantinople."})
Q("wh_302", 3, "medium", "Why are the Ottoman, Safavid, and Mughal states called 'gunpowder empires'?", ["They used firearms and cannons to expand and rule",
  "They were the first to invent gunpowder", "They sold gunpowder to Europe", "They banned firearms for their subjects"], "A",
  "Gunpowder weapons helped them conquer and centralize power.",
  {"B": "Gunpowder was invented in China centuries earlier.", "C": "The name is about military power, not trade.",
   "D": "The name describes how they used weapons to expand."})
Q("wh_303", 3, "medium", "Who were the Janissaries?", ["Elite Ottoman soldiers taken as boys through the devshirme", "Mughal regional administrators",
  "Safavid religious scholars", "Russian nobles who served the tsar"], "A",
  "Christian boys were taken, converted to Islam, and trained.",
  {"B": "Mughal officials were zamindars and mansabdars.", "C": "Safavid scholars were Shia ulama.", "D": "Those were boyars."})
Q("wh_304", 3, "medium", "What was a major religious difference between the Ottomans and Safavids?", ["Ottomans were Sunni, Safavids were Shia",
  "Ottomans were Shia, Safavids were Sunni", "Ottomans were Orthodox Christian", "Safavids followed Sikhism"], "A",
  "The Sunni–Shia split fueled their rivalry.",
  {"B": "It's the other way around.", "C": "The Ottomans were Muslim rulers.", "D": "Sikhism arose in the Mughal lands of India."})
Q("wh_305", 3, "hard", "How did Mughal emperor Akbar treat his many Hindu subjects?", ["He promoted religious tolerance and ended the jizya tax",
  "He forced them to convert to Islam", "He reinstated the jizya tax", "He banned Hindu temples"], "A",
  "Akbar built a diverse administration and welcomed debate among faiths.",
  {"B": "Akbar didn't force conversion.", "C": "That was Aurangzeb, a later emperor.", "D": "That's closer to Aurangzeb's policies."})

Q("wh_401", 4, "easy", "Which technologies helped Europeans sail across oceans after 1450?", ["The caravel and magnetic compass", "The steam engine",
  "Ironclad warships", "The telegraph"], "A",
  "Ships and navigation tools, many from Asia and the Islamic world, made long voyages possible.",
  {"B": "The steam engine came in the 1700s–1800s.", "C": "Ironclads were 1800s.", "D": "The telegraph was 1800s."})
Q("wh_402", 4, "medium", "What was the Atlantic slave trade's main purpose?", ["Supplying labor to plantations in the Americas", "Supplying soldiers to European armies",
  "Supplying miners to West African gold fields", "Supplying servants to Asian courts"], "A",
  "Sugar and other cash crops relied on enslaved African labor.",
  {"B": "Enslaved people were sent mostly to plantations.", "C": "The trade moved people out of Africa.",
   "D": "The Atlantic trade went to the Americas."})
Q("wh_403", 4, "medium", "Where did much of the silver mined in Spanish America end up?", ["China", "The Ottoman Empire", "Russia", "West Africa"], "A",
  "China's demand for silver (to pay taxes) drew it across the Pacific and Indian Oceans.",
  {"B": "Some reached the Ottomans, but China drew the most.", "C": "Russia wasn't a major silver destination.",
   "D": "West Africa traded gold, not imported silver."})
Q("wh_404", 4, "medium", "What were joint-stock companies like the Dutch East India Company?", ["Businesses that pooled investors' money to share trading risk",
  "Government departments that ran colonies", "Religious missions to Asia", "Guilds of skilled craftsmen"], "A",
  "Investors bought shares in ventures too risky for one person.",
  {"B": "They were private (though they had their own armies).", "C": "Missions were run by religious orders.",
   "D": "Guilds organized craftsmen, not overseas trade."})
Q("wh_405", 4, "hard", "What was the casta system in Spanish America?", ["A social hierarchy based on racial ancestry", "Spain's forced labor system for Natives",
  "The Inca system of labor service", "A tax paid by non-Muslims"], "A",
  "Peninsulares were at the top; enslaved Africans and Natives at the bottom.",
  {"B": "That's the encomienda.", "C": "That's the mit'a.", "D": "That's the jizya."})

Q("wh_501", 5, "easy", "What did Enlightenment thinkers like John Locke argue?", ["People have natural rights to life, liberty, and property",
  "Kings rule by divine right", "Government should control all trade", "The church should run government"], "A",
  "These ideas inspired the American and French Revolutions.",
  {"B": "That's what Enlightenment thinkers challenged.", "C": "That's mercantilism, which Adam Smith criticized.",
   "D": "Enlightenment thinkers pushed to separate church and state."})
Q("wh_502", 5, "medium", "Which revolution created the first independent state led by formerly enslaved people?", ["Haitian Revolution", "French Revolution",
  "American Revolution", "Mexican War of Independence"], "A",
  "Led by Toussaint Louverture and others, Haiti won independence in 1804.",
  {"B": "France abolished slavery in 1794 but wasn't such a state.", "C": "The US kept slavery.",
   "D": "Mexico's independence (1821) was led by creoles and mestizos."})
Q("wh_503", 5, "medium", "What did Simón Bolívar lead?", ["Independence movements in northern South America", "The revolution in Haiti",
  "The unification of Italy", "Mexico's war for independence"], "A",
  "He freed lands that became Venezuela, Colombia, Ecuador, and more.",
  {"B": "That was Toussaint Louverture.", "C": "That was Garibaldi and Cavour.", "D": "That began with Miguel Hidalgo."})
Q("wh_504", 5, "medium", "What drove the unification of Germany in 1871?", ["Nationalism, led by Otto von Bismarck", "A socialist workers' revolution",
  "The Catholic Church's support", "Napoleon's conquest"], "A",
  "Bismarck's 'blood and iron' wars united the German states under Prussia.",
  {"B": "Bismarck opposed socialists.", "C": "Bismarck clashed with the Church (the Kulturkampf).",
   "D": "Napoleon fell in 1815, decades earlier."})
Q("wh_505", 5, "hard", "What was the Meiji Restoration (1868)?", ["Japan's rapid modernization and industrialization", "China's attempt to adopt Western weapons",
  "Russia's freeing of the serfs", "A peasant rebellion in China"], "A",
  "Japan adopted Western technology and institutions and soon became an imperial power.",
  {"B": "That's China's Self-Strengthening Movement.", "C": "That was 1861 in Russia.", "D": "That's the Taiping Rebellion."})

Q("wh_601", 6, "easy", "Where did the Industrial Revolution begin?", ["Great Britain", "China", "France", "The United States"], "A",
  "Coal, iron, capital, and colonial markets helped Britain industrialize first.",
  {"B": "China had advanced industries but didn't industrialize with machines first.", "C": "France industrialized later.",
   "D": "The US industrialized later, partly copying British machines."})
Q("wh_602", 6, "medium", "What caused the Opium Wars?", ["China tried to stop British opium sales", "China invaded British India",
  "Britain wanted to stop the spread of Christianity in China", "Russia and China fought over the border"], "A",
  "Britain forced China to open trade and give up Hong Kong.",
  {"B": "China didn't invade India.", "C": "The wars were about trade, not religion.", "D": "Those were different conflicts."})
Q("wh_603", 6, "medium", "What did the Berlin Conference (1884–85) do?", ["Set rules for European powers dividing Africa", "Ended the Napoleonic Wars",
  "Unified Germany", "Ended the First World War"], "A",
  "It sped up the 'Scramble for Africa' with no Africans present.",
  {"B": "That was the Congress of Vienna (1815).", "C": "Germany unified in 1871.", "D": "That was the Treaty of Versailles (1919)."})
Q("wh_604", 6, "medium", "What did Karl Marx argue?", ["Workers would overthrow capitalism", "Free markets should run without government",
  "Government should protect workers through reforms only", "Industry should be abolished"], "A",
  "He predicted class struggle would end capitalism.",
  {"B": "That's closer to Adam Smith's laissez-faire.", "C": "That's reformist socialism, which Marx saw as not enough.",
   "D": "Marx wanted workers to own industry, not end it."})
Q("wh_605", 6, "hard", "Why did many Indians and Chinese migrate as indentured laborers in the 1800s?", ["To work on plantations after slavery was abolished",
  "To settle colonies their own governments founded", "To escape the Black Death", "To work in European factories"], "A",
  "They filled labor needs in places like the Caribbean, Fiji, and Africa.",
  {"B": "Most went to colonies ruled by Europeans.", "C": "The Black Death was the 1300s.", "D": "Most went to plantations and mines."})

Q("wh_701", 7, "easy", "Which event set off World War I?", ["The assassination of Archduke Franz Ferdinand", "Germany's invasion of Poland",
  "The bombing of Pearl Harbor", "The Russian Revolution"], "A",
  "June 1914 in Sarajevo; alliances turned it into a world war.",
  {"B": "That started WWII in 1939.", "C": "That brought the US into WWII.", "D": "That was 1917, during the war."})
Q("wh_702", 7, "medium", "What did the Treaty of Versailles (1919) do to Germany?", ["Blamed it for the war and demanded reparations",
  "Let it keep its colonies", "Divided it into four zones", "Made it join the League of Nations right away"], "A",
  "Its harsh terms bred resentment the Nazis exploited.",
  {"B": "Germany lost its colonies.", "C": "That happened after WWII.", "D": "Germany was kept out at first."})
Q("wh_703", 7, "medium", "What happened in the Russian Revolution of 1917?", ["The Bolsheviks took power", "The tsar's power was restored",
  "Russia joined the Central Powers", "A lasting liberal democracy was formed"], "A",
  "Lenin's Bolsheviks seized power and pulled Russia out of the war.",
  {"B": "The tsar was overthrown.", "C": "Russia had fought the Central Powers and made peace with them.",
   "D": "The Provisional Government lasted only months."})
Q("wh_704", 7, "medium", "What was the Holocaust?", ["Nazi Germany's systematic murder of six million Jews and millions of others",
  "The Soviet famine in Ukraine", "Japan's massacre in Nanjing", "The Armenian genocide"], "A",
  "Genocide carried out during WWII.",
  {"B": "That's the Holodomor (1932–33).", "C": "That's the Nanjing Massacre (1937).", "D": "That was carried out by the Ottoman government (1915–23)."})
Q("wh_705", 7, "hard", "What was 'total war' in the world wars?", ["Mobilizing entire societies and economies for the war", "Fighting on every continent at once",
  "Using only professional soldiers", "Refusing all peace talks"], "A",
  "Governments directed industry, rationed goods, and recruited civilians, including women.",
  {"B": "The term is about mobilization, not geography.", "C": "Mass conscription was central.", "D": "The term is about mobilizing society."})

Q("wh_801", 8, "easy", "Which two powers led the Cold War rivalry?", ["The United States and the Soviet Union", "Britain and Germany",
  "China and Japan", "The United States and China only"], "A",
  "Superpowers with competing capitalist and communist systems.",
  {"B": "Britain and Germany were rivals in the world wars.", "C": "They fought in WWII.", "D": "China mattered, but the main rivals were the US and USSR."})
Q("wh_802", 8, "medium", "How did India gain independence in 1947?", ["Largely through nonviolent resistance led by Gandhi", "A long armed revolution like Algeria's",
  "A Soviet-backed uprising", "Purchase from Britain"], "A",
  "Civil disobedience and the costs of WWII pushed Britain to leave.",
  {"B": "Algeria fought a long war (1954–62); India's path was mostly nonviolent.", "C": "The USSR didn't drive it.",
   "D": "Independence wasn't bought."})
Q("wh_803", 8, "medium", "What was the Non-Aligned Movement?", ["Nations refusing to side with either Cold War bloc", "The Western military alliance",
  "The Soviet military alliance", "A Western European trade bloc"], "A",
  "Led by leaders like Nehru, Nasser, and Sukarno.",
  {"B": "That's NATO.", "C": "That's the Warsaw Pact.", "D": "That became the EEC/EU."})
Q("wh_804", 8, "medium", "What was China's Great Leap Forward (1958–62)?", ["Mao's push to industrialize fast, which caused a deadly famine",
  "Mao's campaign to purge 'old' culture with the Red Guards", "Deng Xiaoping's market reforms", "China's first five-year plan with Soviet help"], "A",
  "Tens of millions died in the famine.",
  {"B": "That's the Cultural Revolution (1966–76).", "C": "Those came after 1978.", "D": "That came earlier (1953–57)."})
Q("wh_805", 8, "hard", "Which country ended apartheid in the early 1990s?", ["South Africa", "Rhodesia (Zimbabwe)", "Kenya", "Algeria"], "A",
  "Nelson Mandela became president in 1994.",
  {"B": "Zimbabwe ended white-minority rule in 1980; 'apartheid' was South Africa's system.", "C": "Kenya won independence in 1963.",
   "D": "Algeria won independence from France in 1962."})

Q("wh_901", 9, "easy", "What is globalization?", ["Growing connections among economies and cultures worldwide", "Countries closing borders to protect industry",
  "A single world government", "European empires expanding overseas"], "A",
  "Trade, technology, and migration link the world more closely.",
  {"B": "That's protectionism, the opposite.", "C": "Globalization doesn't mean one government.", "D": "That's imperialism, an earlier era."})
Q("wh_902", 9, "medium", "Which technology most sped up global communication after 1990?", ["The internet", "The telegraph", "Radio", "Satellite TV alone"], "A",
  "It linked people and markets almost instantly.",
  {"B": "The telegraph was 1800s.", "C": "Radio spread in the 1920s.", "D": "Satellites helped, but the internet changed far more."})
Q("wh_903", 9, "medium", "What does the World Trade Organization do?", ["Sets rules for and lowers barriers to international trade",
  "Keeps international peace", "Controls oil prices", "Provides a military alliance"], "A",
  "Founded in 1995 to replace GATT.",
  {"B": "That's the UN's job.", "C": "OPEC tries to influence oil prices.", "D": "That's NATO."})
Q("wh_904", 9, "medium", "Which disease spread worldwide in 2020 because of global travel?", ["COVID-19", "The 1918 influenza", "The Black Death", "Smallpox"], "A",
  "The pandemic spread quickly through air travel networks.",
  {"B": "That was 1918–19.", "C": "That was the 1300s.", "D": "Smallpox was eradicated in 1980."})
Q("wh_905", 9, "hard", "What is a main goal of the European Union?", ["Economic and political cooperation among European nations",
  "A military alliance against the Soviet Union", "Restoring European empires overseas", "Ending all trade with non-members"], "A",
  "It built a single market and, for many members, the euro.",
  {"B": "That's NATO.", "C": "The EU grew as empires ended.", "D": "It trades widely with the world."})
