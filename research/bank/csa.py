"""AP Computer Science A (2025 course, four units). Code questions are run in Java by build.py."""
from _q import maker

SUBJECT = "ap_computer_science_a"
UNITS = {1: "Using Objects and Methods", 2: "Selection and Iteration", 3: "Class Creation", 4: "Data Collections"}
QUESTIONS = []
Q = maker(QUESTIONS)

Q("cs_101", 1, "easy", "What does this print?\n\nint x = 7 / 2;\nSystem.out.println(x);", ["3", "3.5", "4", "7/2"], "A",
  "Both are ints, so integer division drops the remainder: 3.",
  {"B": "int / int gives an int; the .5 is dropped.", "C": "Integer division truncates; it doesn't round up.", "D": "Java evaluates the expression."},
  java="int x = 7 / 2;\nSystem.out.println(x);")
Q("cs_102", 1, "easy", "What does this print?\n\nSystem.out.println(17 % 5);", ["2", "3", "3.4", "5"], "A",
  "% gives the remainder: 17 = 3·5 + 2.", {"B": "3 is the quotient, 17 / 5.", "C": "% gives the remainder, not a decimal.",
  "D": "5 is the divisor."},
  java="System.out.println(17 % 5);")
Q("cs_103", 1, "medium", "What does this print?\n\nString s = \"computer\";\nSystem.out.println(s.substring(2, 5));", ["mpu", "mput", "omp", "ompu"], "A",
  "substring(2, 5) takes indexes 2, 3, 4: m, p, u. The end index is not included.",
  {"B": "The end index 5 isn't included.", "C": "Indexes start at 0, so index 2 is 'm'.", "D": "Start at index 2, not 1."},
  java='String s = "computer";\nSystem.out.println(s.substring(2, 5));')
Q("cs_104", 1, "medium", "What does this print?\n\nString a = \"Hi\";\nSystem.out.println(a + 1 + 2);", ["Hi12", "Hi3", "3Hi", "Error"], "A",
  "Left to right: \"Hi\" + 1 is \"Hi1\", then + 2 is \"Hi12\".", {"B": "Once a String is on the left, + joins text.",
  "C": "The String comes first, so nothing is added as numbers.", "D": "Joining a String and an int is legal."},
  java='String a = "Hi";\nSystem.out.println(a + 1 + 2);')
Q("cs_105", 1, "medium", "What does this print?\n\nSystem.out.println(Math.abs(-4) + Math.pow(2, 3));", ["12.0", "12", "-4.0", "10.0"], "A",
  "4 + 8.0 = 12.0. Math.pow returns a double, so the sum is a double.",
  {"B": "Math.pow returns a double, so the result prints with .0.", "C": "Math.abs makes −4 into 4.", "D": "2³ is 8, so 4 + 8 = 12."},
  java="System.out.println(Math.abs(-4) + Math.pow(2, 3));")
Q("cs_106", 1, "hard", "What does this print?\n\ndouble d = 9.7;\nint n = (int) d;\nSystem.out.println(n);", ["9", "10", "9.7", "Error"], "A",
  "Casting a double to int truncates toward zero: 9.", {"B": "Casting truncates; it doesn't round.",
  "C": "n is an int, so the decimal is gone.", "D": "An explicit cast is allowed."},
  java="double d = 9.7;\nint n = (int) d;\nSystem.out.println(n);")
Q("cs_107", 1, "medium", "What does this print?\n\nString s = \"banana\";\nSystem.out.println(s.indexOf(\"an\"));", ["1", "2", "3", "-1"], "A",
  "The first \"an\" starts at index 1 (b=0, a=1, n=2).", {"B": "Index 2 is 'n'; the match starts at 1.",
  "C": "That's the second \"an\"; indexOf finds the first.", "D": "-1 means not found, but \"an\" is there."},
  java='String s = "banana";\nSystem.out.println(s.indexOf("an"));')
Q("cs_108", 1, "hard", "What does this print?\n\nString a = \"cat\";\nString b = \"car\";\nSystem.out.println(a.compareTo(b) > 0);", ["true", "false", "2", "Error"], "A",
  "'t' comes after 'r', so compareTo returns a positive number.", {"B": "\"cat\" sorts after \"car\".",
  "C": "The expression compares to 0 and prints a boolean.", "D": "compareTo returns an int that can be compared."},
  java='String a = "cat";\nString b = "car";\nSystem.out.println(a.compareTo(b) > 0);')

Q("cs_201", 2, "easy", "What does this print?\n\nint sum = 0;\nfor (int i = 1; i <= 4; i++) {\n  sum += i;\n}\nSystem.out.println(sum);", ["10", "6", "4", "15"], "A",
  "1 + 2 + 3 + 4 = 10.", {"B": "That stops at 3. The loop runs while i <= 4.", "C": "That's the last i, not the sum.",
  "D": "That adds 5 too; the loop stops at 4."},
  java="int sum = 0;\nfor (int i = 1; i <= 4; i++) {\n  sum += i;\n}\nSystem.out.println(sum);")
Q("cs_202", 2, "medium", "What does this print?\n\nint x = 5;\nif (x > 3 && x < 5) {\n  System.out.println(\"A\");\n} else if (x >= 5) {\n  System.out.println(\"B\");\n} else {\n  System.out.println(\"C\");\n}",
  ["B", "A", "C", "AB"], "A",
  "x < 5 is false, so the first test fails; x >= 5 is true.", {"B": "5 < 5 is false.", "C": "The else-if is true, so else doesn't run.",
  "D": "Only one branch of an if/else-if chain runs."},
  java='int x = 5;\nif (x > 3 && x < 5) {\n  System.out.println("A");\n} else if (x >= 5) {\n  System.out.println("B");\n} else {\n  System.out.println("C");\n}')
Q("cs_203", 2, "medium", "How many times does this print \"hi\"?\n\nint k = 10;\nwhile (k > 0) {\n  System.out.println(\"hi\");\n  k -= 3;\n}", ["4", "3", "10", "Forever"], "A",
  "k is 10, 7, 4, 1 (prints each time), then −2 stops it.", {"B": "k = 1 is still > 0, so it prints a 4th time.",
  "C": "k drops by 3 each time, not 1.", "D": "k keeps falling, so the loop ends."},
  java='int k = 10; int c = 0;\nwhile (k > 0) {\n  c++;\n  k -= 3;\n}\nSystem.out.println(c);')
Q("cs_204", 2, "medium", "What does this print?\n\nint count = 0;\nfor (int i = 0; i < 3; i++) {\n  for (int j = 0; j < 4; j++) {\n    count++;\n  }\n}\nSystem.out.println(count);", ["12", "7", "16", "9"], "A",
  "The inner loop runs 4 times for each of 3 outer passes: 3 × 4 = 12.", {"B": "Nested loops multiply, not add.",
  "C": "The outer loop runs 3 times, not 4.", "D": "The inner loop runs 4 times, not 3."},
  java="int count = 0;\nfor (int i = 0; i < 3; i++) {\n  for (int j = 0; j < 4; j++) {\n    count++;\n  }\n}\nSystem.out.println(count);")
Q("cs_205", 2, "hard", "What does this print?\n\nboolean a = true, b = false;\nSystem.out.println(!(a && b) == (!a || !b));", ["true", "false", "Error", "!true"], "A",
  "De Morgan's law: !(a && b) always equals !a || !b.", {"B": "Both sides are always equal, by De Morgan's law.",
  "C": "Comparing two booleans with == is legal.", "D": "Java evaluates the expression to a boolean."},
  java="boolean a = true, b = false;\nSystem.out.println(!(a && b) == (!a || !b));")
Q("cs_206", 2, "medium", "What does this print?\n\nString s = \"\";\nfor (int i = 5; i > 0; i -= 2) {\n  s += i;\n}\nSystem.out.println(s);", ["531", "54321", "53", "5310"], "A",
  "i is 5, 3, 1; then −1 stops the loop.", {"B": "i drops by 2, not 1.", "C": "i = 1 is still > 0, so 1 is added.",
  "D": "The loop stops before i reaches 0 or below."},
  java='String s = "";\nfor (int i = 5; i > 0; i -= 2) {\n  s += i;\n}\nSystem.out.println(s);')
Q("cs_207", 2, "hard", "What does this print?\n\nint n = 0;\nint x = 4;\nif (x > 2 || ++n > 0) {\n  n += 10;\n}\nSystem.out.println(n);", ["10", "11", "1", "0"], "A",
  "Short-circuit: x > 2 is true, so ++n never runs. Then n += 10.", {"B": "|| stops at the first true, so ++n is skipped.",
  "C": "The body runs, adding 10.", "D": "The condition is true, so the body runs."},
  java="int n = 0;\nint x = 4;\nif (x > 2 || ++n > 0) {\n  n += 10;\n}\nSystem.out.println(n);")
Q("cs_208", 2, "easy", "What does this print?\n\nint x = 12;\nif (x % 2 == 0) {\n  System.out.println(\"even\");\n} else {\n  System.out.println(\"odd\");\n}", ["even", "odd", "0", "12"], "A",
  "12 % 2 is 0, so x is even.", {"B": "12 divides evenly by 2.", "C": "The code prints a word, not the remainder.",
  "D": "The code prints a word, not x."},
  java='int x = 12;\nif (x % 2 == 0) {\n  System.out.println("even");\n} else {\n  System.out.println("odd");\n}')

COUNTER = """static class Counter {
  private int count;
  public Counter(int start) { count = start; }
  public void add(int n) { count += n; }
  public int getCount() { return count; }
}"""
Q("cs_301", 3, "easy", "Given a Counter class whose constructor sets count = start and add(n) adds n, what does this print?\n\nCounter c = new Counter(5);\nc.add(3);\nc.add(2);\nSystem.out.println(c.getCount());",
  ["10", "5", "8", "3"], "A", "5 + 3 + 2 = 10.", {"B": "The add calls change count.", "C": "Both add calls run.", "D": "count starts at 5."},
  java="Counter c = new Counter(5);\nc.add(3);\nc.add(2);\nSystem.out.println(c.getCount());", java_extra=COUNTER)
Q("cs_302", 3, "medium", "Why are instance variables usually declared private?", ["To hide data so only the class's methods can change it",
  "So the program runs faster", "So other classes can change them directly", "Because Java requires it"], "A",
  "Encapsulation protects an object's data from outside changes.", {"B": "Access level doesn't change speed.",
  "C": "That's what public would allow.", "D": "Java allows public fields; private is good design."})
Q("cs_303", 3, "medium", "What does this print?\n\nCounter a = new Counter(1);\nCounter b = a;\nb.add(4);\nSystem.out.println(a.getCount());",
  ["5", "1", "4", "Error"], "A",
  "b and a refer to the same object, so adding through b changes what a sees.",
  {"B": "b = a copies the reference, not the object.", "C": "count started at 1, then 4 was added.", "D": "Assigning one reference to another is legal."},
  java="Counter a = new Counter(1);\nCounter b = a;\nb.add(4);\nSystem.out.println(a.getCount());", java_extra=COUNTER)
Q("cs_304", 3, "medium", "What does the keyword this refer to inside a method?", ["The object the method was called on", "The class itself",
  "The method's return value", "The last object created"], "A",
  "this lets an object refer to its own fields and methods.", {"B": "Static members belong to the class; this is an object.",
  "C": "Return values aren't named this.", "D": "It's the object the method runs on."})
Q("cs_305", 3, "hard", "What does this print?\n\nstatic void change(int x) { x = 99; }\n// in main:\nint n = 5;\nchange(n);\nSystem.out.println(n);", ["5", "99", "0", "Error"], "A",
  "Java passes a copy of the int; changing x doesn't change n.", {"B": "Primitives are passed by value.",
  "C": "n keeps its value, 5.", "D": "The code compiles and runs."},
  java="int n = 5;\nchange(n);\nSystem.out.println(n);", java_extra="static void change(int x) { x = 99; }")
Q("cs_306", 3, "medium", "A class has no constructor written. What happens when you call new on it?", ["Java supplies a default no-argument constructor",
  "It won't compile", "The object is null", "Fields must be set by hand first"], "A",
  "With no constructors written, Java adds a default one; fields get default values.",
  {"B": "It compiles with the default constructor.", "C": "new still creates an object.", "D": "Fields get defaults like 0 and null."})
Q("cs_307", 3, "hard", "What does this print?\n\nstatic int count = 0;\n// in main:\nfor (int i = 0; i < 3; i++) { count++; }\nSystem.out.println(count);", ["3", "0", "1", "2"], "A",
  "A static variable is shared; the loop adds 1 three times.", {"B": "The loop changes count.",
  "C": "The loop runs 3 times.", "D": "i goes 0, 1, 2: three passes."},
  java="for (int i = 0; i < 3; i++) { count++; }\nSystem.out.println(count);", java_extra="static int count = 0;")
Q("cs_308", 3, "easy", "Which method header returns a whole number and takes a String?", ["public int count(String s)", "public void count(String s)",
  "public String count(int s)", "public count(String s)"], "A",
  "The return type comes before the name; the parameter goes in parentheses.", {"B": "void returns nothing.",
  "C": "That returns a String and takes an int.", "D": "A method needs a return type (only constructors don't)."})

Q("cs_401", 4, "easy", "What does this print?\n\nint[] a = {4, 8, 15, 16};\nSystem.out.println(a[2]);", ["15", "8", "16", "4"], "A",
  "Arrays start at index 0, so a[2] is the third value.", {"B": "8 is at index 1.", "C": "16 is at index 3.", "D": "4 is at index 0."},
  java="int[] a = {4, 8, 15, 16};\nSystem.out.println(a[2]);")
Q("cs_402", 4, "medium", "What does this print?\n\nint[] a = {3, 1, 4, 1, 5};\nint max = a[0];\nfor (int v : a) {\n  if (v > max) max = v;\n}\nSystem.out.println(max);", ["5", "3", "4", "1"], "A",
  "The loop keeps the largest value it has seen.", {"B": "3 is only the starting value.", "C": "5 is larger than 4.", "D": "1 is the smallest."},
  java="int[] a = {3, 1, 4, 1, 5};\nint max = a[0];\nfor (int v : a) {\n  if (v > max) max = v;\n}\nSystem.out.println(max);")
Q("cs_403", 4, "medium", "What does this print?\n\nArrayList<String> list = new ArrayList<>();\nlist.add(\"a\");\nlist.add(\"b\");\nlist.add(0, \"c\");\nSystem.out.println(list);", ["[c, a, b]", "[a, b, c]", "[a, c, b]", "[c, b, a]"], "A",
  "add(0, \"c\") inserts at the front and shifts the rest right.", {"B": "add(0, ...) inserts at the start, not the end.",
  "C": "Index 0 is the first spot.", "D": "a and b keep their order."},
  java='ArrayList<String> list = new ArrayList<>();\nlist.add("a");\nlist.add("b");\nlist.add(0, "c");\nSystem.out.println(list);')
Q("cs_404", 4, "hard", "What does this print?\n\nint[][] g = {{1, 2, 3}, {4, 5, 6}};\nSystem.out.println(g[1][2] + g.length);", ["8", "9", "7", "5"], "A",
  "g[1][2] is 6 (row 1, column 2) and g.length is 2 rows: 6 + 2 = 8.", {"B": "g.length counts rows (2), not columns (3).",
  "C": "g[1][2] is 6, not 5.", "D": "Row 1 is {4, 5, 6}, column 2 is 6."},
  java="int[][] g = {{1, 2, 3}, {4, 5, 6}};\nSystem.out.println(g[1][2] + g.length);")
Q("cs_405", 4, "hard", "What does this print?\n\nArrayList<Integer> n = new ArrayList<>(List.of(1, 2, 2, 3));\nfor (int i = 0; i < n.size(); i++) {\n  if (n.get(i) == 2) n.remove(i);\n}\nSystem.out.println(n);",
  ["[1, 2, 3]", "[1, 3]", "[1, 2, 2, 3]", "Error"], "A",
  "Removing at i shifts the next 2 into spot i, then i++ skips it. A classic bug: loop backward to fix it.",
  {"B": "The second 2 slides into the removed spot and gets skipped.", "C": "One 2 is removed.",
   "D": "Removing inside an index loop doesn't throw; it skips items."},
  java="ArrayList<Integer> n = new ArrayList<>(List.of(1, 2, 2, 3));\nfor (int i = 0; i < n.size(); i++) {\n  if (n.get(i) == 2) n.remove(i);\n}\nSystem.out.println(n);")
Q("cs_406", 4, "medium", "What does this print?\n\nint[] a = {2, 4, 6};\nint total = 0;\nfor (int i = 0; i < a.length; i++) total += a[i];\nSystem.out.println(total / a.length);", ["4", "12", "3", "4.0"], "A",
  "Sum 12, divided by 3 elements = 4 (int division).", {"B": "That's the sum; divide by the length.",
  "C": "That divides 12 by 4. The array has 3 elements.", "D": "int / int gives an int, printed without .0."},
  java="int[] a = {2, 4, 6};\nint total = 0;\nfor (int i = 0; i < a.length; i++) total += a[i];\nSystem.out.println(total / a.length);")
Q("cs_407", 4, "medium", "Which error happens when code reads a[5] from an array of length 5?", ["ArrayIndexOutOfBoundsException", "NullPointerException",
  "ArithmeticException", "It returns 0"], "A",
  "Valid indexes are 0 to 4.", {"B": "That happens when using a null reference.", "C": "That's for dividing an int by zero.",
  "D": "Java checks bounds and throws an exception."})
Q("cs_408", 4, "hard", "Binary search on a sorted list of 1,000 items needs at most about how many comparisons?", ["10", "500", "1,000", "100"], "A",
  "Each step halves the list: 2¹⁰ = 1,024 ≥ 1,000.", {"B": "That's half the list, closer to linear search's average.",
  "C": "That's linear search's worst case.", "D": "Halving 1,000 reaches 1 in about 10 steps."},
  check="ceiling(log(1000, 2))")
