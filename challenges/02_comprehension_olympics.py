"""
╔══════════════════════════════════════════════════════════════╗
║           CHALLENGE 02: COMPREHENSION OLYMPICS               ║
║                                                              ║
║   After Lesson 2 — Control Flow & Loops                      ║
║   Difficulty: ⚡ Spark → 🔥 Flame → 🌋 Inferno               ║
║   Time: ~30 minutes                                          ║
╚══════════════════════════════════════════════════════════════╝

Welcome to the Comprehension Olympics, where every problem must be
solved with a SINGLE comprehension expression.

Rules:
  - No multi-line solutions. One comprehension per challenge.
  - You can use list, dict, or set comprehensions — pick the right one.
  - No imports (unless the challenge explicitly allows it).
  - Replace the `# YOUR CODE HERE` placeholder with your solution.
  - Run the file to check your answers against expected output.

Each challenge has a hint function. Call it if you're stuck for 10 min.
But try first — the struggle is the point.
"""


# ============================================================
# HINT SYSTEM
# ============================================================
# Each hint is wrapped in a function so it doesn't spoil anything
# until you explicitly call it.

def hint(challenge_num):
    """Print the hint for a given challenge number."""
    hints = {
        1: "Filter with a condition: [x for x in items if <condition>]",
        2: "str has methods like .upper(), .lower(), .title()...",
        3: "You can call a function inside a comprehension: [func(x) for x in ...]",
        4: "Dict comprehension: {key_expr: value_expr for item in iterable}",
        5: "A set comprehension uses curly braces: {expr for item in iterable}",
        6: "enumerate() gives you (index, value) pairs. Combine with a condition.",
        7: "Nested comprehension: [expr for outer in iterable for inner in outer]",
        8: "Think about which type of comprehension removes duplicates automatically...\n"
           "    Then think about how to pair items from two lists (zip? indexing?).",
        9: "You can nest a conditional expression inside: (a if cond else b)\n"
           "    Combined with a comprehension, this gives you transform + filter power.",
        10: "Multiple `for` clauses and a condition. Think: for row for col if condition.\n"
            "    The output should pair each row with each col that meets the criteria.",
    }
    if challenge_num in hints:
        print(f"\n  💡 Hint for Challenge {challenge_num}:")
        print(f"     {hints[challenge_num]}\n")
    else:
        print(f"  No hint found for challenge {challenge_num}")


def check(challenge_num, got, expected):
    """Check if the answer matches expected output."""
    # Normalize for comparison (handle set ordering, etc.)
    passed = got == expected
    icon = "✅" if passed else "❌"
    print(f"  {icon} Challenge {challenge_num}: {'PASS' if passed else 'FAIL'}")
    if not passed:
        print(f"     Expected: {expected}")
        print(f"     Got:      {got}")
    return passed


print("=" * 60)
print("  🏅 COMPREHENSION OLYMPICS — Let the games begin!")
print("=" * 60)
print()


# ============================================================
# CHALLENGE 1: Filter Even Numbers  [⚡ Spark]
# ============================================================
# Given a list of numbers, produce a list of only the even ones.

numbers_1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]

# Expected: [2, 4, 6, 8, 10, 12]
result_1 = None  # YOUR CODE HERE

# check(1, result_1, [2, 4, 6, 8, 10, 12])


# ============================================================
# CHALLENGE 2: Shout at Fruits  [⚡ Spark]
# ============================================================
# Given a list of fruit names, produce a list where each name is
# UPPERCASED and has "!" appended.
# "apple" → "APPLE!"

fruits = ["apple", "banana", "cherry", "dragonfruit", "elderberry"]

# Expected: ["APPLE!", "BANANA!", "CHERRY!", "DRAGONFRUIT!", "ELDERBERRY!"]
result_2 = None  # YOUR CODE HERE

# check(2, result_2, ["APPLE!", "BANANA!", "CHERRY!", "DRAGONFRUIT!", "ELDERBERRY!"])


# ============================================================
# CHALLENGE 3: Squares of Odds  [⚡ Spark]
# ============================================================
# Given a list of numbers, produce a list of the SQUARES of only
# the ODD numbers.

numbers_3 = list(range(1, 11))  # [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Expected: [1, 9, 25, 49, 81]
result_3 = None  # YOUR CODE HERE

# check(3, result_3, [1, 9, 25, 49, 81])


# ============================================================
# CHALLENGE 4: Word Length Map  [🔥 Flame]
# ============================================================
# Given a list of words, create a DICTIONARY mapping each word to
# its length.

words_4 = ["python", "is", "more", "fun", "than", "javascript"]

# Expected: {"python": 6, "is": 2, "more": 4, "fun": 3, "than": 4, "javascript": 10}
result_4 = None  # YOUR CODE HERE

# check(4, result_4, {"python": 6, "is": 2, "more": 4, "fun": 3, "than": 4, "javascript": 10})


# ============================================================
# CHALLENGE 5: Unique First Letters  [🔥 Flame]
# ============================================================
# Given a list of words, produce a SET of unique first letters
# (lowercased).

words_5 = ["Python", "promises", "Async", "await", "Pandas", "arrays", "pickle"]

# Expected: {"p", "a"}
result_5 = None  # YOUR CODE HERE

# check(5, result_5, {"p", "a"})


# ============================================================
# CHALLENGE 6: Index of Long Words  [🔥 Flame]
# ============================================================
# Given a list of words, produce a list of INDICES where the word
# has more than 5 characters.

words_6 = ["cat", "elephant", "dog", "rhinoceros", "ant", "hippopotamus", "bee"]

# Expected: [1, 3, 5]
result_6 = None  # YOUR CODE HERE

# check(6, result_6, [1, 3, 5])


# ============================================================
# CHALLENGE 7: Flatten Nested Lists  [🔥 Flame]
# ============================================================
# Given a list of lists, produce a single flat list of all elements.

nested_7 = [[1, 2, 3], [4, 5], [6], [7, 8, 9, 10]]

# Expected: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
result_7 = None  # YOUR CODE HERE

# check(7, result_7, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10])


# ============================================================
# CHALLENGE 8: Unique Pair Mapping  [🌋 Inferno]
# ============================================================
# Given two lists of the same length, create a DICTIONARY that
# maps each item from `keys` to the corresponding item from
# `values`, but ONLY if the value is not None.

keys_8 = ["name", "age", "email", "phone", "city"]
values_8 = ["Ada", 36, None, "555-1234", None]

# Expected: {"name": "Ada", "age": 36, "phone": "555-1234"}
result_8 = None  # YOUR CODE HERE

# check(8, result_8, {"name": "Ada", "age": 36, "phone": "555-1234"})


# ============================================================
# CHALLENGE 9: FizzBuzz in One Line  [🌋 Inferno]
# ============================================================
# The classic FizzBuzz, but as a single list comprehension.
# For numbers 1-20:
#   - Divisible by 3 and 5 → "FizzBuzz"
#   - Divisible by 3 only → "Fizz"
#   - Divisible by 5 only → "Buzz"
#   - Otherwise → the number itself (as an int)

# Expected: [1, 2, "Fizz", 4, "Buzz", "Fizz", 7, 8, "Fizz", "Buzz",
#            11, "Fizz", 13, 14, "FizzBuzz", 16, 17, "Fizz", 19, "Buzz"]
result_9 = None  # YOUR CODE HERE

expected_9 = [1, 2, "Fizz", 4, "Buzz", "Fizz", 7, 8, "Fizz", "Buzz",
              11, "Fizz", 13, 14, "FizzBuzz", 16, 17, "Fizz", 19, "Buzz"]
# check(9, result_9, expected_9)


# ============================================================
# CHALLENGE 10: Matrix Coordinate Finder  [🌋 Inferno]
# ============================================================
# Given a 2D grid (list of lists), find all coordinates (row, col)
# where the value is greater than a threshold.
# Return as a list of (row, col) tuples.

grid_10 = [
    [10, 25, 3,  40],
    [5,  50, 8,  12],
    [30, 2,  60, 7],
    [1,  45, 15, 80],
]
threshold = 20

# Expected: [(0,1), (0,3), (1,1), (2,0), (2,2), (3,1), (3,3)]
result_10 = None  # YOUR CODE HERE

expected_10 = [(0, 1), (0, 3), (1, 1), (2, 0), (2, 2), (3, 1), (3, 3)]
# check(10, result_10, expected_10)


# ============================================================
# SCOREBOARD
# ============================================================
print()
print("=" * 60)
print("  🏅 COMPREHENSION OLYMPICS — Results")
print("=" * 60)
print()
print("  Uncomment the check() calls above to see your results!")
print()
print("  Remember: if you're stuck, call hint(n) for challenge n.")
print("  Example: hint(7)")
print()
print("  🥇 All 10 passed = Comprehension Champion")
print("  🥈 7-9 passed    = Strong Contender")
print("  🥉 4-6 passed    = Solid Foundation")
print("  📚 1-3 passed    = Re-read Lesson 2's comprehension section")
print()


# ============================================================
# BONUS: STYLE CHALLENGE
# ============================================================
# Go back and see if any of your solutions can be made more
# readable. A comprehension that's too clever is worse than a
# simple for-loop. The Pythonic sweet spot is:
#
#   "Clear enough that your future self won't curse you"
#
# If your comprehension wraps past ~80 characters, consider
# breaking it across lines:
#
#   result = [
#       transform(item)
#       for item in collection
#       if condition(item)
#   ]
