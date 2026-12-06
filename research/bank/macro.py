"""AP Macroeconomics."""
from _q import maker

SUBJECT = "ap_economics_macro"
UNITS = {1: "Basic Economic Concepts", 2: "Economic Indicators and the Business Cycle", 3: "National Income and Price Determination",
         4: "Financial Sector", 5: "Long-Run Consequences of Stabilization Policies", 6: "Open Economy: International Trade and Finance"}
QUESTIONS = []
Q = maker(QUESTIONS)

Q("ma_101", 1, "easy", "Maya can work a $60 shift or go to a free concert. She goes to the concert. What is her opportunity cost?", ["The $60 she would have earned",
  "Nothing, since the concert is free", "The price of a concert ticket", "The enjoyment of the concert"], "A",
  "Opportunity cost is the value of the best option given up: the $60 shift.",
  {"B": "Free to enter isn't free: she gives up the shift.", "C": "There was no ticket price.", "D": "That's what she gets, not what she gives up."})
Q("ma_102", 1, "medium", "Country A can make 10 cloth or 5 wine. Country B can make 6 cloth or 6 wine. Who has the comparative advantage in wine?",
  ["Country B", "Country A", "Neither", "Both"], "A",
  "A gives up 2 cloth per wine; B gives up 1 cloth per wine. B's opportunity cost is lower.",
  {"B": "A gives up 2 cloth per wine, more than B's 1.", "C": "Their opportunity costs differ, so one has it.",
   "D": "Only one can have the lower opportunity cost for a good."})
Q("ma_103", 1, "medium", "A production possibilities curve bows outward. What does that show?", ["Increasing opportunity cost",
  "Constant opportunity cost", "Unemployment", "Economic growth"], "A",
  "Resources aren't equally suited to both goods, so each extra unit costs more of the other.",
  {"B": "Constant cost gives a straight line.", "C": "Unemployment is a point inside the curve.", "D": "Growth shifts the curve out."})
Q("ma_104", 1, "medium", "An economy produces at a point inside its PPC. What does that mean?", ["Resources are unemployed or used inefficiently",
  "It's producing at full capacity", "The point is unattainable", "The economy is growing"], "A",
  "It could make more of both goods with the resources it has.", {"B": "Full capacity is on the curve.",
  "C": "Points outside are unattainable.", "D": "Growth shifts the curve outward."})
Q("ma_105", 1, "hard", "Country A can make 10 cloth or 5 wine. What is its opportunity cost of 1 cloth?", ["0.5 wine", "2 wine", "5 wine", "10 wine"], "A",
  "10 cloth costs 5 wine, so 1 cloth costs 5/10 = 0.5 wine.", {"B": "That's the cost of 1 wine in cloth.",
  "C": "That's the cost of all 10 cloth.", "D": "10 is the amount of cloth."},
  check="5/10")

Q("ma_201", 2, "easy", "Which is counted in this year's GDP?", ["A new car built this year", "A used car sold this year",
  "A stock purchase", "A government Social Security check"], "A",
  "GDP counts final goods and services produced this year.", {"B": "It was counted when it was made.",
  "C": "Buying stock is a financial transfer, not production.", "D": "Transfer payments aren't payment for production."})
Q("ma_202", 2, "medium", "190 people are employed and 10 are unemployed. What is the unemployment rate?", ["5%", "5.26%", "10%", "95%"], "A",
  "Rate = unemployed/labor force = 10/(190 + 10) = 5%.", {"B": "Divide by the whole labor force, 200, not 190.",
  "C": "10 is a count, not a rate.", "D": "That's the employed share."},
  check="100*10/200")
Q("ma_203", 2, "medium", "Nominal GDP is $1,200 billion and the GDP deflator is 120. What is real GDP?", ["$1,000 billion", "$1,440 billion",
  "$1,080 billion", "$10 billion"], "A",
  "Real GDP = nominal/deflator × 100 = 1200/120 × 100 = $1,000 billion.", {"B": "Divide by the deflator, don't multiply.",
  "C": "That subtracts 120.", "D": "Multiply by 100 after dividing."},
  check="1200/120*100")
Q("ma_204", 2, "medium", "The CPI rises from 200 to 210. What is the inflation rate?", ["5%", "10%", "4.76%", "210%"], "A",
  "(210 − 200)/200 × 100 = 5%.", {"B": "10 is the change in points. Divide by 200.", "C": "Divide by the starting value, 200.",
  "D": "That's the new CPI."},
  check="100*(210-200)/200")
Q("ma_205", 2, "hard", "A factory worker loses her job to a robot and lacks the skills for open jobs. What type of unemployment is this?",
  ["Structural", "Frictional", "Cyclical", "Seasonal"], "A",
  "A mismatch between workers' skills and available jobs is structural.", {"B": "Frictional is time between jobs for someone qualified.",
  "C": "Cyclical comes from recessions.", "D": "Seasonal follows the time of year."})

Q("ma_301", 3, "easy", "The MPC is 0.8. What is the spending multiplier?", ["5", "1.25", "0.8", "4"], "A",
  "1/(1 − MPC) = 1/0.2 = 5.", {"B": "That's 1/MPC.", "C": "That's the MPC.", "D": "That's the tax multiplier's size, MPC/MPS."},
  check="1/(1-0.8)")
Q("ma_302", 3, "medium", "Government spending rises $20 billion and the MPC is 0.75. What is the most real GDP can rise?", ["$80 billion",
  "$15 billion", "$26.7 billion", "$60 billion"], "A",
  "Multiplier = 1/0.25 = 4; 4 × $20 billion = $80 billion.", {"B": "That's 0.75 × 20, only the first round.",
  "C": "That's 20/0.75.", "D": "That uses the tax multiplier, 3."},
  check="20/(1-0.75)")
Q("ma_303", 3, "medium", "Aggregate demand rises in the short run. What happens?", ["Price level and real output both rise",
  "Price level rises, output falls", "Both fall", "Only output rises"], "A",
  "Moving along an upward-sloping SRAS, more demand raises both the price level and output.",
  {"B": "That's a supply shock.", "C": "More demand pushes both up.", "D": "SRAS slopes up, so prices rise too."})
Q("ma_304", 3, "medium", "The MPC is 0.8. What is the tax multiplier?", ["−4", "−5", "4", "−0.8"], "A",
  "−MPC/MPS = −0.8/0.2 = −4.", {"B": "That's the spending multiplier with a minus sign.", "C": "A tax cut raises GDP, so a tax increase lowers it: negative.",
  "D": "That's −MPC."},
  check="-0.8/0.2")
Q("ma_305", 3, "hard", "A sharp rise in oil prices shifts short-run aggregate supply left. What results?", ["Higher prices and lower output (stagflation)",
  "Lower prices and higher output", "Higher prices and higher output", "No change in the short run"], "A",
  "SRAS moves left along AD: prices up, output down.", {"B": "That's a rightward SRAS shift.", "C": "That's an AD increase.",
  "D": "Supply shocks hit right away."})

Q("ma_401", 4, "easy", "The required reserve ratio is 10%. What is the money multiplier?", ["10", "0.1", "9", "100"], "A",
  "1/0.10 = 10.", {"B": "That's the ratio itself.", "C": "1/rr, not 1/rr − 1.", "D": "1/0.1 = 10."}, check="1/0.10")
Q("ma_402", 4, "medium", "The Fed buys government bonds on the open market. What happens?", ["The money supply rises and interest rates fall",
  "The money supply falls and interest rates rise", "Taxes fall", "The reserve ratio rises"], "A",
  "The Fed pays banks, adding reserves, so banks lend more: more money, lower rates.",
  {"B": "That's selling bonds.", "C": "Taxes are fiscal policy.", "D": "That's a different tool."})
Q("ma_403", 4, "medium", "$1,000 is deposited and the reserve ratio is 20%. What is the most new money the banking system can create through loans?",
  ["$4,000", "$5,000", "$800", "$200"], "A",
  "Excess reserves = $800. Multiplier = 1/0.2 = 5. 800 × 5 = $4,000.",
  {"B": "That multiplies the whole deposit. Only excess reserves can be lent.", "C": "That's just the first bank's loan.",
   "D": "That's the required reserves."},
  check="1000*(1-0.2)/0.2")
Q("ma_404", 4, "medium", "A loan's nominal interest rate is 7% and inflation is 3%. What is the real interest rate?", ["4%", "10%", "2.33%", "21%"], "A",
  "Real ≈ nominal − inflation = 7 − 3 = 4%.", {"B": "Subtract inflation, don't add.", "C": "Subtract, don't divide.", "D": "Subtract, don't multiply."},
  check="7-3")
Q("ma_405", 4, "hard", "Money demand rises and the Fed keeps the money supply fixed. What happens to the nominal interest rate?", ["It rises",
  "It falls", "It stays the same", "It becomes zero"], "A",
  "With a vertical money supply, more demand for money raises its price, the interest rate.",
  {"B": "That would follow a fall in money demand.", "C": "Demand shifted, so the equilibrium changes.", "D": "Higher demand pushes rates up."})

Q("ma_501", 5, "medium", "What does the long-run Phillips curve look like?", ["Vertical at the natural rate of unemployment",
  "Downward sloping", "Horizontal", "Upward sloping"], "A",
  "In the long run, inflation doesn't change unemployment, which returns to its natural rate.",
  {"B": "That's the short-run curve.", "C": "No standard Phillips curve is horizontal.", "D": "No standard Phillips curve slopes up."})
Q("ma_502", 5, "medium", "Government borrows heavily to cover a deficit. What is crowding out?", ["Higher interest rates reduce private investment",
  "Taxes rise to pay the debt", "Imports replace domestic goods", "Banks run out of reserves"], "A",
  "Government borrowing raises demand for loanable funds, pushing up rates and squeezing out private borrowing.",
  {"B": "That's a possible later effect, not crowding out.", "C": "That's about trade.", "D": "That's unrelated."})
Q("ma_503", 5, "medium", "Using MV = PY: M = 100, V = 5, and real output Y = 250. What is the price level P?", ["2", "1250", "0.5", "0.4"], "A",
  "P = MV/Y = 500/250 = 2.", {"B": "That's V × Y. Solve for P: P = MV/Y.", "C": "That's Y/MV, upside down.", "D": "That's M/Y. Include V."},
  check="100*5/250")
Q("ma_504", 5, "hard", "A country invests heavily in education and new technology. What happens in the long run?", ["LRAS and the PPC shift outward",
  "LRAS shifts left", "Only AD shifts right", "The natural rate of unemployment rises"], "A",
  "More human capital and better technology raise potential output.", {"B": "Investment raises capacity.",
  "C": "It also raises potential output, not just spending.", "D": "Better skills usually lower it."})
Q("ma_505", 5, "hard", "Along the short-run Phillips curve, what does expansionary policy do?", ["Lowers unemployment and raises inflation",
  "Raises unemployment and lowers inflation", "Lowers both", "Raises both"], "A",
  "More demand moves the economy up the SRPC: less unemployment, more inflation.",
  {"B": "That's contractionary policy.", "C": "The SRPC shows a tradeoff.", "D": "The SRPC shows a tradeoff."})

Q("ma_601", 6, "easy", "The US dollar appreciates against the euro. What happens to US exports to Europe?", ["They become more expensive for Europeans",
  "They become cheaper for Europeans", "Nothing", "They're banned"], "A",
  "Each euro buys fewer dollars, so US goods cost Europeans more.", {"B": "That happens when the dollar depreciates.",
  "C": "Exchange rates change relative prices.", "D": "Exchange rates don't ban trade."})
Q("ma_602", 6, "medium", "US interest rates rise relative to other countries. What happens to the dollar?", ["It appreciates as foreign capital flows in",
  "It depreciates", "Nothing", "It becomes fixed"], "A",
  "Higher returns attract foreign savers, who need dollars, raising demand for the dollar.",
  {"B": "Higher demand raises its value.", "C": "Capital flows respond to rates.", "D": "Rates don't fix exchange rates."})
Q("ma_603", 6, "medium", "Which is part of a country's current account?", ["Net exports of goods and services", "Foreign purchases of US stocks",
  "A US firm buying a factory abroad", "Central bank reserves of gold"], "A",
  "The current account records trade in goods and services, plus income and transfers.",
  {"B": "That's the financial account.", "C": "That's the financial account.", "D": "That's official reserves."})
Q("ma_604", 6, "medium", "1 US dollar trades for 0.8 euros. How many dollars does 1 euro buy?", ["1.25", "0.8", "0.2", "1.8"], "A",
  "1/0.8 = 1.25 dollars per euro.", {"B": "That's euros per dollar.", "C": "That's 1 − 0.8.", "D": "That adds 1."}, check="1/0.8")
Q("ma_605", 6, "hard", "A country puts a tariff on imported steel. What is the most likely effect?", ["Domestic steel producers gain and steel buyers pay more",
  "Steel gets cheaper for buyers", "Imports of steel rise", "Domestic producers lose"], "A",
  "The tax raises the price of imports, shielding domestic producers and raising prices for buyers.",
  {"B": "The tariff raises the price.", "C": "Imports fall.", "D": "They face less foreign competition."})
