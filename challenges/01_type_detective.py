"""
╔══════════════════════════════════════════════════════════════╗
║               CHALLENGE 01: TYPE DETECTIVE                   ║
║                                                              ║
║   After Lesson 1 — Python Mindset for JS Devs               ║
║   Difficulty: ⚡ Spark to 🔥 Flame                           ║
║   Time: ~20 minutes                                          ║
╚══════════════════════════════════════════════════════════════╝

Welcome, detective. Your mission: predict the TYPE and VALUE of each
expression below BEFORE you uncomment and run it.

How to play:
  1. Read the commented-out expression
  2. Write your prediction in the blanks
  3. Uncomment the reveal line and run the file
  4. Check if your JS brain led you astray

Scoring:
  - Correct type AND value: 2 points
  - Correct type OR value: 1 point
  - Wrong on both: 0 points (but you learned something!)
  - 30+ points: Certified Pythonista
  - 20-29: Getting there — your JS reflexes are fading
  - <20: Re-read Lesson 1, no shame in it

Answers are at the very bottom in a comment block. NO PEEKING until
you've gone through all of them.
"""

# ============================================================
# HOW THIS WORKS
# ============================================================
# For each puzzle:
#   1. Read the expression
#   2. Fill in your_prediction_type and your_prediction_value
#   3. Uncomment the "reveal" line to check
#   4. Keep score!

score = 0

def reveal(puzzle_num, expression_result, your_type_guess, your_value_guess):
    """Helper to check your prediction."""
    actual_type = type(expression_result).__name__
    actual_value = repr(expression_result)
    type_correct = your_type_guess.lower() == actual_type.lower()
    value_correct = your_value_guess == actual_value or str(your_value_guess) == str(expression_result)
    points = (1 if type_correct else 0) + (1 if value_correct else 0)

    status = {0: "❌ Nope!", 1: "🤏 Half credit!", 2: "✅ Nailed it!"}[points]
    print(f"  Puzzle {puzzle_num:>2}: {status}")
    print(f"    Expression result: {actual_value}")
    print(f"    Type: {actual_type}")
    if not type_correct:
        print(f"    You guessed type: {your_type_guess} — actual: {actual_type}")
    if not value_correct:
        print(f"    You guessed value: {your_value_guess} — actual: {actual_value}")
    print()
    return points


print("=" * 60)
print("  🔍 TYPE DETECTIVE — Begin Investigation")
print("=" * 60)
print()


# ============================================================
# ROUND 1: WARM-UP — "I know this... right?"
# ============================================================

# --- Puzzle 1 ---
# In JS: typeof (1 + 1.0) === "number"
# In Python...
expression_1 = 1 + 1.0
# YOUR PREDICTIONS:
#   Type:  ???
#   Value: ???
# Uncomment the next line when ready:
# score += reveal(1, expression_1, "???", "???")


# --- Puzzle 2 ---
# In JS: "5" * 3 === 15  (implicit coercion!)
# In Python...
expression_2 = "5" * 3
# YOUR PREDICTIONS:
#   Type:  ???
#   Value: ???
# score += reveal(2, expression_2, "???", "???")


# --- Puzzle 3 ---
# JS dev instinct: True and False are just 1 and 0... right?
expression_3 = True + True + True
# YOUR PREDICTIONS:
#   Type:  ???
#   Value: ???
# score += reveal(3, expression_3, "???", "???")


# --- Puzzle 4 ---
# In JS: [] == false  → true (wat)
# In Python, what's the bool of an empty list?
expression_4 = bool([])
# YOUR PREDICTIONS:
#   Type:  ???
#   Value: ???
# score += reveal(4, expression_4, "???", "???")


# ============================================================
# ROUND 2: TRUTHINESS GAUNTLET
# ============================================================

# --- Puzzle 5 ---
# The "falsy squad" of Python. Which of these is truthy?
expression_5 = bool("0")
# YOUR PREDICTIONS:
#   Type:  ???
#   Value: ???
# score += reveal(5, expression_5, "???", "???")


# --- Puzzle 6 ---
# What about the number zero as a string?
expression_6 = bool(0.0)
# YOUR PREDICTIONS:
#   Type:  ???
#   Value: ???
# score += reveal(6, expression_6, "???", "???")


# --- Puzzle 7 ---
# None is falsy. But is it equal to False?
expression_7 = None == False
# YOUR PREDICTIONS:
#   Type:  ???
#   Value: ???
# score += reveal(7, expression_7, "???", "???")


# --- Puzzle 8 ---
# The "and" operator doesn't always return a boolean...
hungry = True
fridge_contents = "leftover pizza"
expression_8 = hungry and fridge_contents
# YOUR PREDICTIONS:
#   Type:  ???
#   Value: ???
# score += reveal(8, expression_8, "???", "???")


# --- Puzzle 9 ---
# Same trick, different day
user_name = ""
expression_9 = user_name or "Anonymous Llama"
# YOUR PREDICTIONS:
#   Type:  ???
#   Value: ???
# score += reveal(9, expression_9, "???", "???")


# ============================================================
# ROUND 3: MUTABILITY MAYHEM
# ============================================================

# --- Puzzle 10 ---
# The classic mutable trap
the_plan = [1, 2, 3]
the_backup = the_plan
the_plan.append(4)
expression_10 = the_backup
# YOUR PREDICTIONS:
#   Type:  ???
#   Value: ???
# score += reveal(10, expression_10, "???", "???")


# --- Puzzle 11 ---
# Now try it with a tuple...
coordinates = (10, 20, 30)
# coordinates.append(40)  # <-- What happens if you uncomment this?
expression_11 = type(coordinates).__name__
# YOUR PREDICTIONS:
#   Type:  ???
#   Value: ???
# score += reveal(11, expression_11, "???", "???")


# --- Puzzle 12 ---
# String "mutation" — does it work?
greeting = "hello"
shouted = greeting.upper()
expression_12 = greeting  # Did greeting change?
# YOUR PREDICTIONS:
#   Type:  ???
#   Value: ???
# score += reveal(12, expression_12, "???", "???")


# --- Puzzle 13 ---
# Dict keys: what's allowed?
sneaky_dict = {True: "yes", 1: "one", 1.0: "one point oh"}
expression_13 = len(sneaky_dict)
# YOUR PREDICTIONS (this one is TRICKY):
#   Type:  ???
#   Value: ???
# score += reveal(13, expression_13, "???", "???")


# ============================================================
# ROUND 4: IDENTITY CRISIS
# ============================================================

# --- Puzzle 14 ---
# == vs is — the Python version of === confusion
a = [1, 2, 3]
b = [1, 2, 3]
expression_14 = a is b
# YOUR PREDICTIONS:
#   Type:  ???
#   Value: ???
# score += reveal(14, expression_14, "???", "???")


# --- Puzzle 15 ---
# But what about small integers?
x = 256
y = 256
expression_15 = x is y
# YOUR PREDICTIONS:
#   Type:  ???
#   Value: ???
# score += reveal(15, expression_15, "???", "???")


# --- Puzzle 16 ---
# None identity
mystery_value = None
expression_16 = mystery_value is None
# YOUR PREDICTIONS:
#   Type:  ???
#   Value: ???
# score += reveal(16, expression_16, "???", "???")


# ============================================================
# ROUND 5: TYPE COERCION SHOWDOWN (JS vs Python)
# ============================================================

# --- Puzzle 17 ---
# In JS: 1 == "1" → true, 1 === "1" → false
# In Python...
expression_17 = 1 == "1"
# YOUR PREDICTIONS:
#   Type:  ???
#   Value: ???
# score += reveal(17, expression_17, "???", "???")


# --- Puzzle 18 ---
# In JS: [] + [] → "" (don't ask)
# In Python...
expression_18 = [] + []
# YOUR PREDICTIONS:
#   Type:  ???
#   Value: ???
# score += reveal(18, expression_18, "???", "???")


# --- Puzzle 19 ---
# In JS: "5" - 3 → 2 (coercion strikes again)
# In Python, "5" - 3 would be a TypeError, but what about this?
expression_19 = int("5") - 3
# YOUR PREDICTIONS:
#   Type:  ???
#   Value: ???
# score += reveal(19, expression_19, "???", "???")


# --- Puzzle 20 ---
# The grand finale: chained comparison
# In JS: 1 < 2 < 3 → true (but for the wrong reason!)
# In JS: 3 > 2 > 1 → true (same trick)
# But JS: (1 < 2) < 3 → true because (true < 3) → (1 < 3) → true
# In Python, chained comparisons actually work correctly:
expression_20 = 1 < 2 < 3
# YOUR PREDICTIONS:
#   Type:  ???
#   Value: ???
# score += reveal(20, expression_20, "???", "???")


# ============================================================
# BONUS ROUND: "Wait, what?"
# ============================================================

# --- Puzzle B1 ---
# Tuples are weird — or are they?
expression_b1 = (1)      # Is this a tuple?
expression_b1_type = type(expression_b1).__name__
# YOUR PREDICTIONS:
#   Type:  ???
#   Value: ???
# score += reveal("B1", expression_b1_type, "???", "???")


# --- Puzzle B2 ---
# The comma is the real tuple maker
expression_b2 = (1,)
expression_b2_type = type(expression_b2).__name__
# YOUR PREDICTIONS:
#   Type:  ???
#   Value: ???
# score += reveal("B2", expression_b2_type, "???", "???")


# ============================================================
# FINAL SCORE
# ============================================================
print("=" * 60)
print(f"  🏆 YOUR FINAL SCORE: {score} / 44")
print("=" * 60)
if score >= 38:
    print("  Detective rank: 🕵️ Master Sleuth — Python types fear you")
elif score >= 30:
    print("  Detective rank: 🔍 Senior Inspector — solid instincts")
elif score >= 20:
    print("  Detective rank: 🧐 Junior Detective — getting there!")
else:
    print("  Detective rank: 👶 Rookie — revisit Lesson 1, no shame in that")
print()
print("  Pro tip: The puzzles you got WRONG are the most valuable.")
print("  Go back, re-read the expression, and figure out WHY.")
print()


# ============================================================
# 🚫 ANSWERS BELOW — NO PEEKING UNTIL YOU'VE TRIED THEM ALL 🚫
# ============================================================
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#  (seriously, scroll back up and try them first)
#
#
#
#
#
#
#
#
#
#
#
#
#
"""
╔══════════════════════════════════════════════════════════════╗
║                    ANSWER KEY                                ║
╚══════════════════════════════════════════════════════════════╝

Puzzle 1:  float, 2.0
  → int + float promotes to float (no "number" type in Python)

Puzzle 2:  str, '555'
  → String * int = string repetition (NOT numeric multiplication!)
  → JS would coerce "5" to 5 and give 15. Python repeats the string.

Puzzle 3:  int, 3
  → bool is a subclass of int. True == 1, False == 0.
  → True + True + True is literally 1 + 1 + 1

Puzzle 4:  bool, False
  → Empty containers ([], {}, set(), "", 0, None) are all falsy

Puzzle 5:  bool, True
  → "0" is a non-empty string — it's truthy!
  → In JS, this would also be truthy, but it's a common confusion point.

Puzzle 6:  bool, False
  → 0.0 is falsy, just like 0

Puzzle 7:  bool, False
  → None is NOT equal to False. None is only equal to None.
  → But bool(None) is False (None is falsy, just not False itself)

Puzzle 8:  str, 'leftover pizza'
  → `and` returns the last truthy value (or the first falsy one)
  → Same behavior as JS's && — but many JS devs don't realize Python
    does this too because Python uses words instead of symbols

Puzzle 9:  str, 'Anonymous Llama'
  → `or` returns the first truthy value
  → Empty string is falsy, so it falls through to the default
  → This is the Pythonic equivalent of JS's: name || "default"

Puzzle 10: list, [1, 2, 3, 4]
  → the_backup and the_plan point to the SAME list object
  → Mutating one mutates the other. Use list.copy() or [:] to avoid this.

Puzzle 11: str, 'tuple'
  → We asked for type().__name__, which is a string
  → Tuples are immutable — .append() would raise AttributeError

Puzzle 12: str, 'hello'
  → Strings are immutable. .upper() returns a NEW string.
  → greeting itself is unchanged.

Puzzle 13: int, 1
  → This is the sneakiest one! True == 1 == 1.0 in Python
  → So True, 1, and 1.0 all hash to the same key
  → Each subsequent assignment overwrites the value but keeps the
    FIRST key. Result: {True: 'one point oh'} — just 1 entry.

Puzzle 14: bool, False
  → `is` checks identity (same object in memory), not equality
  → Two separate list literals create two separate objects
  → Use == for value comparison, `is` only for None/singletons

Puzzle 15: bool, True
  → CPython caches small integers (-5 to 256)
  → So 256 is 256 → True (same cached object)
  → But 257 is 257 might be False! (implementation detail, not guaranteed)

Puzzle 16: bool, True
  → None is a singleton. There's exactly one None object.
  → `is None` is the correct way to check for None (not ==)

Puzzle 17: bool, False
  → Python does NOT do type coercion in comparisons
  → int and str are different types → not equal, period
  → This is the biggest relief coming from JS

Puzzle 18: list, []
  → [] + [] concatenates two empty lists → empty list
  → In JS, [] + [] → "" because JS converts arrays to strings first (!!)
  → Python is sane here

Puzzle 19: int, 2
  → You have to explicitly convert with int(), float(), str()
  → Python refuses to guess. "Explicit is better than implicit."

Puzzle 20: bool, True
  → Python's chained comparison: 1 < 2 < 3 means (1 < 2) AND (2 < 3)
  → In JS, 1 < 2 < 3 evaluates as (true) < 3 → 1 < 3 → true
    (correct answer, wrong reason!)
  → Python gets this right by design. Chains are ANDed together.

Puzzle B1: str, 'int'
  → (1) is just 1 with parentheses for grouping — NOT a tuple!
  → Parentheses alone don't make a tuple. The comma does.

Puzzle B2: str, 'tuple'
  → (1,) IS a tuple — the trailing comma is what creates it
  → This catches everyone exactly once. Now you know.
"""
