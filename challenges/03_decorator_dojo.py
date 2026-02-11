"""
╔══════════════════════════════════════════════════════════════╗
║             CHALLENGE 03: DECORATOR DOJO                     ║
║                                                              ║
║   After Lesson 3 — Functions, Scope & Data Modeling          ║
║   Difficulty: 🔥 Flame → 🌋 Inferno                          ║
║   Time: ~35 minutes                                          ║
╚══════════════════════════════════════════════════════════════╝

In this dojo, you'll build 5 decorators of increasing power.

Decorators are just higher-order functions with @ syntax sugar.
You already know this from JS middleware/wrapper patterns —
now you'll master the Pythonic version.

Rules:
  - Implement each decorator where marked
  - Run the file — test cases will tell you if you're right
  - Use functools.wraps to preserve function metadata
  - Each challenge builds on concepts from the previous one

Belt rankings:
  ⬜ White Belt  — Complete challenges 1-2
  🟡 Yellow Belt — Complete challenges 1-3
  🟤 Brown Belt  — Complete challenges 1-4
  ⚫ Black Belt  — Complete all 5
"""

import time
import functools


# ============================================================
# HINT SYSTEM
# ============================================================

def hint(challenge_num):
    """Reveal a hint for the given challenge number."""
    hints = {
        1: [
            "Capture time.time() before and after calling the wrapped function.",
            "Use functools.wraps(func) on your inner wrapper.",
            "Return the result of the original function — don't accidentally swallow it!",
        ],
        2: [
            "This decorator takes ARGUMENTS, so you need three levels of nesting:\n"
            "       def retry(max_attempts):      ← receives decorator args\n"
            "           def decorator(func):       ← receives the function\n"
            "               def wrapper(*args):    ← called when function is called\n",
            "Catch Exception in a try/except inside a loop.",
            "On the last attempt, let the exception propagate (re-raise it).",
        ],
        3: [
            "Use zip() to pair parameter annotations with actual arguments.",
            "inspect.signature(func).parameters gives you parameter info.",
            "Or keep it simple: use func.__annotations__ and match by name.",
            "isinstance(arg, expected_type) is your friend.",
        ],
        4: [
            "Use a dictionary as your cache — the key is the arguments tuple.",
            "Be careful: only hashable arguments can be dict keys.",
            "For simplicity, convert args to a tuple key: (args, tuple(kwargs.items()))",
            "Bonus: add a .cache attribute to your wrapper so users can inspect it.",
        ],
        5: [
            "Track call timestamps in a list (use a collections.deque for efficiency).",
            "Before each call, remove timestamps older than 1 second.",
            "If there are too many recent calls, sleep until a slot opens up.",
            "time.time() gives you the current timestamp as a float.",
        ],
    }
    if challenge_num in hints:
        print(f"\n  🥋 Hints for Challenge {challenge_num} (revealed progressively):")
        for i, h in enumerate(hints[challenge_num], 1):
            print(f"     {i}. {h}")
        print()
    else:
        print(f"  No hints for challenge {challenge_num}")


# ============================================================
# TEST HARNESS
# ============================================================

_pass_count = 0
_fail_count = 0

def test(description, condition):
    """Simple test assertion."""
    global _pass_count, _fail_count
    if condition:
        _pass_count += 1
        print(f"    ✅ {description}")
    else:
        _fail_count += 1
        print(f"    ❌ {description}")


# ============================================================
# CHALLENGE 1: @timer  [🔥 Flame]
# ============================================================
# Build a decorator that prints how long a function took to execute.
#
# Requirements:
#   - Print: "⏱ <function_name> took <time>s"
#   - Time should be formatted to 4 decimal places
#   - Preserve the original function's name and docstring
#   - Return the original function's return value
#
# Example:
#   @timer
#   def slow_add(a, b):
#       time.sleep(0.1)
#       return a + b
#
#   result = slow_add(2, 3)
#   # Prints: "⏱ slow_add took 0.1002s"
#   # result == 5

def timer(func):
    """YOUR CODE HERE — replace this entire function body."""
    pass


# --- Tests for Challenge 1 ---
print("\n🥋 Challenge 1: @timer")
print("-" * 40)

if timer is not None and timer.__class__.__name__ == 'function':
    @timer
    def sleepy_square(n):
        """Squares a number, slowly."""
        time.sleep(0.05)
        return n ** 2

    try:
        result = sleepy_square(4)
        test("Returns correct value", result == 16)
        test("Preserves function name", sleepy_square.__name__ == "sleepy_square")
        test("Preserves docstring", sleepy_square.__doc__ == "Squares a number, slowly.")
    except Exception as e:
        test(f"Should not raise an error (got: {e})", False)
else:
    print("    ⏭  Skipped — implement the timer decorator first")


# ============================================================
# CHALLENGE 2: @retry(max_attempts=3)  [🔥 Flame]
# ============================================================
# Build a decorator WITH ARGUMENTS that retries a function if it
# raises an exception.
#
# Requirements:
#   - Accept a max_attempts parameter (default: 3)
#   - Print "⚠ Attempt <n>/<max> for <func_name> failed: <error>"
#   - On success, return the result
#   - On final failure, re-raise the original exception
#   - Preserve function metadata
#
# Example:
#   @retry(max_attempts=3)
#   def flaky_api_call():
#       if random.random() < 0.7:
#           raise ConnectionError("Server busy")
#       return {"data": "success"}

def retry(max_attempts=3):
    """YOUR CODE HERE — replace this entire function body."""
    pass


# --- Tests for Challenge 2 ---
print("\n🥋 Challenge 2: @retry(max_attempts=3)")
print("-" * 40)

if retry is not None:
    _attempt_counter = 0

    try:
        @retry(max_attempts=5)
        def fail_then_succeed():
            """Fails 3 times, then succeeds."""
            global _attempt_counter
            _attempt_counter += 1
            if _attempt_counter < 4:
                raise ValueError(f"Not yet (attempt {_attempt_counter})")
            return "finally!"

        _attempt_counter = 0
        result = fail_then_succeed()
        test("Returns value on eventual success", result == "finally!")
        test("Took 4 attempts", _attempt_counter == 4)
        test("Preserves function name", fail_then_succeed.__name__ == "fail_then_succeed")

        @retry(max_attempts=2)
        def always_fails():
            raise RuntimeError("Permanent failure")

        try:
            always_fails()
            test("Raises on exhausted attempts", False)
        except RuntimeError:
            test("Raises on exhausted attempts", True)

    except Exception as e:
        test(f"Should not raise unexpected error (got: {e})", False)
else:
    print("    ⏭  Skipped — implement the retry decorator first")


# ============================================================
# CHALLENGE 3: @validate_types  [🌋 Inferno]
# ============================================================
# Build a decorator that checks argument types against type hints
# at runtime.
#
# Requirements:
#   - Read the function's type annotations
#   - Before calling the function, check each annotated argument
#   - If a type doesn't match, raise TypeError with a clear message:
#     "Argument '<name>' expected <expected_type>, got <actual_type>"
#   - Ignore arguments without annotations
#   - Preserve function metadata
#
# Example:
#   @validate_types
#   def greet(name: str, times: int) -> str:
#       return (name + "! ") * times
#
#   greet("Ada", 3)       # Works fine
#   greet("Ada", "three") # Raises TypeError

import inspect

def validate_types(func):
    """YOUR CODE HERE — replace this entire function body."""
    pass


# --- Tests for Challenge 3 ---
print("\n🥋 Challenge 3: @validate_types")
print("-" * 40)

if validate_types is not None and validate_types.__class__.__name__ == 'function':
    try:
        @validate_types
        def add_numbers(a: int, b: int) -> int:
            """Adds two integers."""
            return a + b

        @validate_types
        def concat(text: str, n: int):
            return text * n

        @validate_types
        def no_annotations(x, y):
            return x + y

        test("Valid types work", add_numbers(2, 3) == 5)
        test("Preserves function name", add_numbers.__name__ == "add_numbers")

        try:
            add_numbers("2", 3)
            test("Rejects wrong type for 'a'", False)
        except TypeError as e:
            test("Rejects wrong type for 'a'", "a" in str(e) and "str" in str(e).lower())

        test("String concat works with valid types", concat("ha", 3) == "hahaha")

        try:
            concat("ha", "3")
            test("Rejects wrong type for 'n'", False)
        except TypeError:
            test("Rejects wrong type for 'n'", True)

        test("No annotations = no checking", no_annotations(1, 2) == 3)
        test("No annotations = no checking (mixed)", no_annotations("a", "b") == "ab")

    except Exception as e:
        test(f"Should not raise unexpected error (got: {e})", False)
else:
    print("    ⏭  Skipped — implement the validate_types decorator first")


# ============================================================
# CHALLENGE 4: @memoize  [🌋 Inferno]
# ============================================================
# Build a decorator that caches function results.
#
# Requirements:
#   - Cache based on all positional and keyword arguments
#   - Return cached result if the same args are seen again
#   - Add a `.cache` attribute to the wrapper (a dict) for inspection
#   - Add a `.cache_clear()` method to reset the cache
#   - Preserve function metadata
#
# This is basically what functools.lru_cache does — build it yourself!
#
# Example:
#   @memoize
#   def fibonacci(n):
#       if n < 2: return n
#       return fibonacci(n - 1) + fibonacci(n - 2)
#
#   fibonacci(30)            # Fast! (without memoize, this is painfully slow)
#   print(fibonacci.cache)   # Shows all cached values
#   fibonacci.cache_clear()  # Resets

def memoize(func):
    """YOUR CODE HERE — replace this entire function body."""
    pass


# --- Tests for Challenge 4 ---
print("\n🥋 Challenge 4: @memoize")
print("-" * 40)

if memoize is not None and memoize.__class__.__name__ == 'function':
    try:
        _call_count = 0

        @memoize
        def expensive_multiply(a, b):
            """Multiplies two numbers, expensively."""
            global _call_count
            _call_count += 1
            return a * b

        _call_count = 0
        test("First call computes", expensive_multiply(3, 4) == 12)
        test("Called function once", _call_count == 1)

        expensive_multiply(3, 4)
        test("Second call uses cache", _call_count == 1)

        expensive_multiply(5, 6)
        test("Different args trigger new call", _call_count == 2)

        test("Cache is accessible", hasattr(expensive_multiply, 'cache'))
        test("Cache has entries", len(expensive_multiply.cache) == 2)
        test("Preserves function name", expensive_multiply.__name__ == "expensive_multiply")

        # Test cache_clear
        if hasattr(expensive_multiply, 'cache_clear'):
            expensive_multiply.cache_clear()
            test("cache_clear() empties cache", len(expensive_multiply.cache) == 0)
            expensive_multiply(3, 4)
            test("After clear, function is called again", _call_count == 3)
        else:
            test("cache_clear() method exists", False)

        # The real test: recursive fibonacci
        @memoize
        def fib(n):
            if n < 2:
                return n
            return fib(n - 1) + fib(n - 2)

        start = time.time()
        result = fib(80)
        elapsed = time.time() - start
        test(f"fib(80) = {result} computed in {elapsed:.4f}s", elapsed < 1.0)

    except Exception as e:
        test(f"Should not raise unexpected error (got: {e})", False)
else:
    print("    ⏭  Skipped — implement the memoize decorator first")


# ============================================================
# CHALLENGE 5: @rate_limit(calls_per_second=5)  [🌋 Inferno]
# ============================================================
# Build a decorator that limits how often a function can be called.
#
# Requirements:
#   - Accept a calls_per_second parameter
#   - Track recent call timestamps
#   - If the rate limit would be exceeded, sleep until a slot opens
#   - Print "🚦 Rate limited — waiting {wait:.2f}s" when throttling
#   - Return the function's result normally
#   - Preserve function metadata
#
# This is essential for API clients — you'll use this pattern constantly
# when working with LLM APIs (rate limits are real!).
#
# Example:
#   @rate_limit(calls_per_second=2)
#   def call_api(prompt):
#       return f"Response to: {prompt}"
#
#   # First 2 calls are instant, 3rd call waits ~0.5s

from collections import deque

def rate_limit(calls_per_second=5):
    """YOUR CODE HERE — replace this entire function body."""
    pass


# --- Tests for Challenge 5 ---
print("\n🥋 Challenge 5: @rate_limit(calls_per_second=5)")
print("-" * 40)

if rate_limit is not None:
    try:
        @rate_limit(calls_per_second=10)
        def quick_func(x):
            """A quick function."""
            return x * 2

        # First batch should be fast
        start = time.time()
        results = [quick_func(i) for i in range(10)]
        first_batch = time.time() - start
        test("First 10 calls return correct values", results == [i * 2 for i in range(10)])

        # Next call should be rate-limited (we just used our 10/second budget)
        start = time.time()
        quick_func(99)
        delay = time.time() - start
        test(f"11th call was delayed ({delay:.2f}s)", delay > 0.05)
        test("Preserves function name", quick_func.__name__ == "quick_func")

    except Exception as e:
        test(f"Should not raise unexpected error (got: {e})", False)
else:
    print("    ⏭  Skipped — implement the rate_limit decorator first")


# ============================================================
# FINAL RESULTS
# ============================================================
print()
print("=" * 60)
total = _pass_count + _fail_count
print(f"  🥋 DOJO RESULTS: {_pass_count}/{total} tests passed")
print("=" * 60)

if _fail_count == 0 and _pass_count > 0:
    print("  ⚫ BLACK BELT — You are the decorator master.")
elif _pass_count >= 15:
    print("  🟤 BROWN BELT — Almost there, keep pushing!")
elif _pass_count >= 10:
    print("  🟡 YELLOW BELT — Solid foundation, nice work!")
elif _pass_count >= 5:
    print("  ⬜ WHITE BELT — Good start! Keep going.")
else:
    print("  🧘 Still warming up — revisit Lesson 3's decorator section.")

print()
print("  Remember: hint(n) gives you help for challenge n.")
print("  Example: hint(3)")
print()
