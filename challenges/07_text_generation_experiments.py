"""
╔══════════════════════════════════════════════════════════════╗
║      CHALLENGE 07: TEXT GENERATION EXPERIMENTS                ║
║                                                              ║
║   After Lesson 7 — LLM Foundations via Pure Python            ║
║   Difficulty: 🔥 Flame → 🌋 Inferno                          ║
║   Time: ~45 minutes                                          ║
╚══════════════════════════════════════════════════════════════╝

Extend the toy text generator from Lesson 7 with real sampling
strategies used in production LLMs: top-k, nucleus (top-p),
temperature tuning, diversity measurement, and perplexity.

You've built the core engine. Now you'll add the knobs and dials
that make language generation actually *useful*. These are the exact
same techniques that control how ChatGPT, Claude, and every other
LLM decide what token to generate next.

Standard library only. No numpy, no ML libs. Just you and math.

Rules:
  - Implement each function where marked
  - Run the file to check against expected behaviors
  - Hints available via hint(section_name)
  - The sample corpus is provided — no external files needed
"""

import collections
import math
import random
import re
from collections import Counter


# ============================================================
# HINT SYSTEM
# ============================================================

def hint(section):
    """Reveal hints: 'ngram', 'topk', 'topp', 'creativity', 'perplexity', 'compare'"""
    hints = {
        "ngram": [
            "An n-gram model stores: given the last (n-1) words, what comes next?",
            "Use a dict of Counters: {('the', 'big'): Counter({'dog': 3, 'cat': 1})}",
            "To get probabilities, divide each count by the total for that context.",
        ],
        "topk": [
            "Sort the next-token distribution by probability (descending).",
            "Keep only the top K tokens.",
            "Re-normalize: divide each kept probability by the sum of kept probs.",
            "Then sample from this filtered distribution.",
        ],
        "topp": [
            "Sort by probability (descending). Accumulate probabilities.",
            "Keep adding tokens until the cumulative probability exceeds P.",
            "Include the token that pushed you over the threshold!",
            "Re-normalize and sample from the kept set.",
        ],
        "creativity": [
            "Distinct-N: count unique n-grams / total n-grams.",
            "Higher distinct-N means more diverse text.",
            "Type-token ratio (TTR) = unique_words / total_words.",
            "Vocabulary richness measures how repetitive the text is.",
        ],
        "perplexity": [
            "Perplexity = exp(-1/N * sum(log(P(word_i | context))))",
            "Lower perplexity = model is less 'surprised' by the text.",
            "If a word has probability 0, use a small smoothing value (1e-10).",
            "N is the total number of predicted tokens.",
        ],
        "compare": [
            "Generate multiple samples at each setting and average the metrics.",
            "Try temperatures: [0.2, 0.5, 0.8, 1.0, 1.5, 2.0]",
            "Try n-gram sizes: [2, 3, 4, 5] — what changes?",
            "Higher n = more coherent but less creative (copies more from source).",
        ],
    }
    if section in hints:
        print(f"\n  💡 Hints for {section.upper()}:")
        for i, h in enumerate(hints[section], 1):
            print(f"     {i}. {h}")
        print()
    else:
        print(f"  Available sections: {', '.join(hints.keys())}")


# ============================================================
# SAMPLE CORPUS
# ============================================================
# A chunk of text for training our toy models. Long enough to build
# decent n-gram statistics, short enough to be readable.

CORPUS = """
The old wizard sat by the fire, stirring his tea with a silver spoon.
The fire crackled and popped, sending sparks up the chimney like tiny
stars escaping into the night. He had seen many winters come and go,
each one bringing new stories and old memories. The cat slept by the
fire, dreaming of mice and moonlight. The wizard smiled, knowing that
some stories are best told in the quiet of the evening, when the fire
burns low and the shadows dance on the walls.

Outside, the wind howled through the ancient trees, carrying whispers
of forgotten kingdoms and lost treasures. The wizard had traveled to
many of those kingdoms in his youth, seeking knowledge and adventure.
Now he was content to sit by the fire and let the stories come to him.

The apprentice arrived late, as usual, carrying a stack of dusty books
and a worried expression. The wizard looked up from his tea and smiled.
Every apprentice thinks the world is ending, he thought, until they learn
that the world has been ending since the beginning, and somehow it keeps
going. The fire crackled in agreement.

The books contained ancient spells and forgotten languages, maps of places
that no longer existed, and recipes for potions that probably should not
be brewed by anyone without proper training. The apprentice opened the
first book and began to read aloud, stumbling over words that had not
been spoken in centuries. The wizard listened patiently, correcting the
pronunciation of particularly dangerous incantations.

Magic, the wizard explained, is not about power. It is about understanding.
Understanding the fire, the wind, the earth, and the water. Understanding
the words that shape reality and the silence between them. The apprentice
nodded, pretending to understand, and turned the page. The cat opened one
eye, judged them both, and went back to sleep.

The night deepened, and the fire burned lower. The wizard told stories of
dragons and scholars, of cities built on clouds and libraries hidden
underground. He spoke of the great experiment that created the first
thinking machine, a device of gears and starlight that could answer any
question but always answered with another question. The apprentice
scribbled notes furiously, already imagining the papers they would write.

In the end, the wizard said, all knowledge comes down to this: ask better
questions. The fire agreed, the cat agreed, and somewhere in the distance
a wolf howled at the moon, which was the wolf's way of asking a question
that only the moon could answer.
"""


# ============================================================
# PROVIDED: N-Gram Model Builder
# ============================================================
# This is given to you — it's the foundation from Lesson 7.
# Study it, then use it for the exercises below.

def tokenize(text):
    """Simple whitespace + punctuation tokenizer.

    Splits on whitespace, keeps punctuation as separate tokens.
    Lowercases everything.
    """
    # Split into words, keeping punctuation attached, then separate it
    tokens = re.findall(r"[a-zA-Z]+|[.,!?;:'\"-]", text.lower())
    return tokens


def build_ngram_model(tokens, n=3):
    """Build an n-gram frequency model.

    Args:
        tokens: List of string tokens
        n: Size of the n-gram (2=bigram, 3=trigram, etc.)

    Returns:
        Dict mapping (n-1)-token tuples to Counter of next tokens.
        Example for n=3:
            {('the', 'fire'): Counter({'crackled': 2, 'burns': 1, ...})}
    """
    model = collections.defaultdict(collections.Counter)
    for i in range(len(tokens) - n + 1):
        context = tuple(tokens[i:i + n - 1])
        next_token = tokens[i + n - 1]
        model[context][next_token] += 1
    return dict(model)


def get_probabilities(model, context):
    """Get probability distribution for the next token given context.

    Args:
        model: N-gram model from build_ngram_model
        context: Tuple of (n-1) tokens

    Returns:
        Dict mapping token -> probability (floats that sum to ~1.0)
        Returns empty dict if context not found in model.
    """
    if context not in model:
        return {}
    counts = model[context]
    total = sum(counts.values())
    return {token: count / total for token, count in counts.items()}


def apply_temperature(probs, temperature=1.0):
    """Apply temperature scaling to a probability distribution.

    Temperature < 1.0 = more deterministic (peaks get sharper)
    Temperature > 1.0 = more random (distribution flattens)
    Temperature = 1.0 = no change

    Args:
        probs: Dict of token -> probability
        temperature: Float, must be > 0

    Returns:
        New dict with temperature-adjusted probabilities.
    """
    if not probs or temperature <= 0:
        return probs

    # Apply temperature: raise each prob to power of 1/T, then renormalize
    adjusted = {}
    for token, p in probs.items():
        if p > 0:
            adjusted[token] = p ** (1.0 / temperature)

    total = sum(adjusted.values())
    if total == 0:
        return probs
    return {token: p / total for token, p in adjusted.items()}


def sample_from_distribution(probs):
    """Sample a single token from a probability distribution.

    Args:
        probs: Dict of token -> probability

    Returns:
        A single token string, sampled according to the probabilities.
    """
    if not probs:
        return None
    tokens = list(probs.keys())
    weights = list(probs.values())
    return random.choices(tokens, weights=weights, k=1)[0]


def generate_basic(model, n, seed_tokens, length=50, temperature=1.0):
    """Generate text using basic temperature sampling (from Lesson 7).

    Args:
        model: N-gram model
        n: N-gram size used to build the model
        seed_tokens: List of (n-1) starting tokens
        length: Number of tokens to generate
        temperature: Sampling temperature

    Returns:
        List of generated tokens (including seed).
    """
    context_size = n - 1
    output = list(seed_tokens)

    for _ in range(length):
        context = tuple(output[-context_size:])
        probs = get_probabilities(model, context)
        if not probs:
            break
        probs = apply_temperature(probs, temperature)
        next_token = sample_from_distribution(probs)
        output.append(next_token)

    return output


# ============================================================
# CHALLENGE 1: Top-K Sampling  [🔥 Flame]
# ============================================================
# Implement top-k sampling: only consider the K most probable
# next tokens, then sample from those.
#
# Why? Without top-k, rare garbage tokens sometimes get selected.
# Top-k cuts off the "long tail" of unlikely tokens.
#
# GPT-2's default was k=40.

def top_k_filter(probs, k):
    """Filter a probability distribution to only the top-K tokens.

    Args:
        probs: Dict of token -> probability
        k: Number of top tokens to keep

    Returns:
        New dict with only top-K tokens, re-normalized to sum to 1.0.
        If k >= len(probs), return original probs unchanged.
    """
    # YOUR CODE HERE
    #
    # Steps:
    #   1. Sort tokens by probability (descending)
    #   2. Keep only the top K
    #   3. Re-normalize (divide each by sum of kept probs)
    pass


def generate_top_k(model, n, seed_tokens, length=50, k=10, temperature=1.0):
    """Generate text using top-k sampling.

    Same as generate_basic, but apply top_k_filter before sampling.

    Args:
        model: N-gram model
        n: N-gram size
        seed_tokens: Starting tokens
        length: Tokens to generate
        k: Top-K parameter
        temperature: Sampling temperature

    Returns:
        List of generated tokens (including seed).
    """
    # YOUR CODE HERE
    pass


# ============================================================
# CHALLENGE 2: Nucleus (Top-P) Sampling  [🔥 Flame]
# ============================================================
# Implement nucleus sampling (Holtzman et al., 2020):
# Instead of a fixed K, keep the smallest set of tokens whose
# cumulative probability exceeds P.
#
# Why? Top-p adapts to the distribution shape. When the model is
# confident, fewer tokens pass the threshold. When uncertain, more
# tokens are included. This gives you the best of both worlds.
#
# Typical values: p=0.9 or p=0.95

def top_p_filter(probs, p):
    """Filter a probability distribution using nucleus (top-p) sampling.

    Args:
        probs: Dict of token -> probability
        p: Cumulative probability threshold (0.0 to 1.0)

    Returns:
        New dict with nucleus tokens only, re-normalized to sum to 1.0.
        Always includes at least one token (the most probable).
    """
    # YOUR CODE HERE
    #
    # Steps:
    #   1. Sort tokens by probability (descending)
    #   2. Accumulate probabilities until sum >= p
    #   3. Include the token that pushed you over the threshold
    #   4. Always include at least the top-1 token
    #   5. Re-normalize
    pass


def generate_top_p(model, n, seed_tokens, length=50, p=0.9, temperature=1.0):
    """Generate text using nucleus (top-p) sampling.

    Same as generate_basic, but apply top_p_filter before sampling.

    Args:
        model: N-gram model
        n: N-gram size
        seed_tokens: Starting tokens
        length: Tokens to generate
        p: Nucleus probability threshold
        temperature: Sampling temperature

    Returns:
        List of generated tokens (including seed).
    """
    # YOUR CODE HERE
    pass


# ============================================================
# CHALLENGE 3: Creativity Score  [🔥 Flame]
# ============================================================
# Build metrics that measure how diverse/creative the generated
# text is. Real researchers use these to evaluate LLM outputs.

def distinct_n(tokens, n):
    """Calculate the Distinct-N metric.

    Distinct-N = (number of unique n-grams) / (total number of n-grams)

    A score of 1.0 means every n-gram is unique (maximum diversity).
    A score near 0.0 means extremely repetitive text.

    Args:
        tokens: List of string tokens
        n: N-gram size for the metric (typically 1, 2, or 3)

    Returns:
        Float between 0.0 and 1.0
    """
    # YOUR CODE HERE
    pass


def type_token_ratio(tokens):
    """Calculate the Type-Token Ratio (TTR).

    TTR = unique_tokens / total_tokens

    Higher TTR = more vocabulary diversity.

    Args:
        tokens: List of string tokens

    Returns:
        Float between 0.0 and 1.0
    """
    # YOUR CODE HERE
    pass


def repetition_rate(tokens, window=10):
    """Calculate how often tokens repeat within a sliding window.

    For each position, check if the token appeared in the previous
    `window` tokens. Return the fraction of tokens that are repeats.

    Lower is better (less repetitive).

    Args:
        tokens: List of string tokens
        window: Size of the lookback window

    Returns:
        Float between 0.0 and 1.0
    """
    # YOUR CODE HERE
    pass


def creativity_score(tokens):
    """Calculate an overall creativity score combining multiple metrics.

    Combines:
        - Distinct-1 (unigram diversity) — weight: 0.2
        - Distinct-2 (bigram diversity) — weight: 0.3
        - Type-token ratio — weight: 0.2
        - 1 - repetition_rate — weight: 0.3

    Args:
        tokens: List of string tokens

    Returns:
        Dict with individual scores and overall weighted score:
        {
            "distinct_1": float,
            "distinct_2": float,
            "ttr": float,
            "repetition": float,
            "overall": float,
        }
    """
    # YOUR CODE HERE
    pass


# ============================================================
# CHALLENGE 4: Perplexity Calculator  [🌋 Inferno]
# ============================================================
# Perplexity measures how "surprised" a model is by a text.
# Lower perplexity = the model predicts the text well.
#
# Perplexity = exp( -1/N * SUM( log(P(token_i | context)) ) )
#
# This is THE standard metric for evaluating language models.

def calculate_perplexity(model, n, tokens):
    """Calculate the perplexity of a token sequence under an n-gram model.

    For each token (after the initial context), look up its probability
    given the preceding (n-1) tokens. Compute the geometric mean of
    the inverse probabilities.

    Args:
        model: N-gram model (from build_ngram_model)
        n: N-gram size used to build the model
        tokens: List of tokens to evaluate

    Returns:
        Float: the perplexity score.
        Returns float('inf') if any token has zero probability
        (unless you add smoothing).

    Tip: Use a small smoothing value (1e-10) for zero-probability tokens
    to avoid math domain errors. Log the smoothing so you know when
    it activates.
    """
    # YOUR CODE HERE
    #
    # Steps:
    #   1. For each position from (n-1) to len(tokens):
    #      a. Get the context: tokens[i-(n-1):i]
    #      b. Get the probability distribution for that context
    #      c. Look up the actual token's probability
    #      d. If probability is 0, use smoothing value
    #      e. Add log(probability) to running sum
    #   2. Divide the sum by N (number of predictions made)
    #   3. Return exp(-average_log_prob)
    pass


# ============================================================
# CHALLENGE 5: Comparison Lab  [🌋 Inferno]
# ============================================================
# Run experiments comparing different generation strategies and
# present the results in a clear, readable format.

def run_comparison(corpus_text=CORPUS, seed_text="the fire"):
    """Run a systematic comparison of generation strategies.

    Generate text using:
        - Basic sampling at temperatures: [0.3, 0.7, 1.0, 1.5]
        - Top-K with k values: [3, 10, 40]
        - Top-P with p values: [0.5, 0.9, 0.95]
        - N-gram sizes: [2, 3, 4]

    For each configuration:
        1. Generate 50 tokens
        2. Calculate creativity score
        3. Calculate perplexity (against the same model)
        4. Record the generated text

    Print a formatted comparison table showing:
        - Configuration name
        - Sample of generated text (first 30 tokens)
        - Creativity score
        - Perplexity

    Args:
        corpus_text: Text to train models on
        seed_text: Starting words for generation

    Returns:
        List of result dicts, each with:
        {
            "config": str (description),
            "text": str (generated text),
            "creativity": dict (from creativity_score),
            "perplexity": float,
        }
    """
    print("=" * 70)
    print("  🔬 TEXT GENERATION COMPARISON LAB")
    print("=" * 70)
    print()

    tokens = tokenize(corpus_text)
    seed_tokens = tokenize(seed_text)
    results = []

    # YOUR CODE HERE
    #
    # For each configuration:
    #   1. Build the model (for different n-gram sizes)
    #   2. Generate text
    #   3. Measure creativity and perplexity
    #   4. Print a formatted row
    #   5. Append to results
    #
    # Suggested format:
    #   print(f"  {config_name:30s} | creativity: {score:.3f} | perplexity: {ppl:8.1f}")
    #   print(f"    → {' '.join(generated_tokens[:30])}...")
    #   print()

    return results


# ============================================================
# TEST SUITE
# ============================================================

def run_tests():
    """Run tests for all challenges."""
    print("=" * 60)
    print("  🧪 TEXT GENERATION EXPERIMENT TESTS")
    print("=" * 60)

    passed = 0
    failed = 0

    def test(desc, condition):
        nonlocal passed, failed
        if condition:
            passed += 1
            print(f"    ✅ {desc}")
        else:
            failed += 1
            print(f"    ❌ {desc}")

    # Setup
    random.seed(42)
    tokens = tokenize(CORPUS)
    model_3 = build_ngram_model(tokens, n=3)
    seed = ("the", "fire")

    # --- Provided functions sanity check ---
    print("\n  📋 Foundation Check:")
    test("Tokenizer works", len(tokens) > 100)
    test("Model has entries", len(model_3) > 20)
    probs = get_probabilities(model_3, ("the", "fire"))
    test("Can get probabilities", len(probs) > 0)
    test("Probabilities sum to ~1", abs(sum(probs.values()) - 1.0) < 0.01)
    basic_output = generate_basic(model_3, 3, list(seed), length=20)
    test("Basic generation works", len(basic_output) > 2)

    # --- Challenge 1: Top-K ---
    print("\n  📋 Challenge 1: Top-K Sampling")
    sample_probs = {"a": 0.4, "b": 0.25, "c": 0.15, "d": 0.1, "e": 0.05, "f": 0.03, "g": 0.02}

    topk_result = top_k_filter(sample_probs, 3)
    if topk_result is not None:
        test("Top-3 keeps 3 tokens", len(topk_result) == 3)
        test("Top-3 keeps highest prob tokens",
             all(t in topk_result for t in ["a", "b", "c"]))
        test("Top-3 re-normalizes to ~1.0",
             abs(sum(topk_result.values()) - 1.0) < 0.01)
        test("Top-3 preserves relative order",
             topk_result.get("a", 0) > topk_result.get("b", 0) > topk_result.get("c", 0))
    else:
        test("top_k_filter returns data (got None)", False)

    # Top-K with k >= len should return original
    topk_big = top_k_filter(sample_probs, 100)
    if topk_big is not None:
        test("K >= vocab returns all tokens", len(topk_big) == len(sample_probs))
    else:
        test("top_k_filter handles large K (got None)", False)

    # Top-K generation
    random.seed(42)
    topk_gen = generate_top_k(model_3, 3, list(seed), length=20, k=5)
    if topk_gen is not None:
        test("Top-K generation produces tokens", len(topk_gen) > 2)
    else:
        test("generate_top_k works (got None)", False)

    # --- Challenge 2: Top-P ---
    print("\n  📋 Challenge 2: Top-P (Nucleus) Sampling")

    topp_result = top_p_filter(sample_probs, 0.7)
    if topp_result is not None:
        test("Top-p=0.7 keeps reasonable count",
             1 <= len(topp_result) <= len(sample_probs))
        test("Top-p includes most probable", "a" in topp_result)
        test("Top-p re-normalizes to ~1.0",
             abs(sum(topp_result.values()) - 1.0) < 0.01)
        # a=0.4, b=0.25 → cumulative 0.65, need c=0.15 → 0.8 > 0.7
        test("Top-p=0.7 includes a, b, c (cum > 0.7)",
             len(topp_result) >= 3)
    else:
        test("top_p_filter returns data (got None)", False)

    # Top-p=1.0 should keep everything
    topp_all = top_p_filter(sample_probs, 1.0)
    if topp_all is not None:
        test("Top-p=1.0 keeps all tokens", len(topp_all) == len(sample_probs))
    else:
        test("top_p_filter handles p=1.0 (got None)", False)

    # Always includes at least one
    topp_tiny = top_p_filter(sample_probs, 0.01)
    if topp_tiny is not None:
        test("Top-p always includes at least 1 token", len(topp_tiny) >= 1)
    else:
        test("top_p_filter handles tiny p (got None)", False)

    random.seed(42)
    topp_gen = generate_top_p(model_3, 3, list(seed), length=20, p=0.9)
    if topp_gen is not None:
        test("Top-P generation produces tokens", len(topp_gen) > 2)
    else:
        test("generate_top_p works (got None)", False)

    # --- Challenge 3: Creativity Score ---
    print("\n  📋 Challenge 3: Creativity Score")

    # Test with repetitive text
    repetitive = ["the"] * 50
    creative_text = "the quick brown fox jumped over the lazy sleeping dog".split()

    d1_rep = distinct_n(repetitive, 1)
    d1_cre = distinct_n(creative_text, 1)
    if d1_rep is not None and d1_cre is not None:
        test("Distinct-1: repetitive < creative", d1_rep < d1_cre)
        test("Distinct-1 of all-same = small value", d1_rep < 0.1)
    else:
        test("distinct_n returns values (got None)", False)

    d2_cre = distinct_n(creative_text, 2)
    if d2_cre is not None:
        test("Distinct-2 returns a value", 0.0 <= d2_cre <= 1.0)
    else:
        test("distinct_n(n=2) works (got None)", False)

    ttr_rep = type_token_ratio(repetitive)
    ttr_cre = type_token_ratio(creative_text)
    if ttr_rep is not None and ttr_cre is not None:
        test("TTR: repetitive < creative", ttr_rep < ttr_cre)
    else:
        test("type_token_ratio returns values (got None)", False)

    rr = repetition_rate(repetitive)
    if rr is not None:
        test("Repetition rate of all-same is high", rr > 0.8)
    else:
        test("repetition_rate returns value (got None)", False)

    cs = creativity_score(creative_text)
    if cs is not None:
        test("creativity_score returns a dict", isinstance(cs, dict))
        test("Has 'overall' key", "overall" in cs)
        test("Overall score is reasonable", 0.0 <= cs.get("overall", -1) <= 1.0)
    else:
        test("creativity_score returns data (got None)", False)

    # --- Challenge 4: Perplexity ---
    print("\n  📋 Challenge 4: Perplexity")

    # Perplexity on the training data itself should be low
    train_ppl = calculate_perplexity(model_3, 3, tokens)
    if train_ppl is not None:
        test("Perplexity on training data is finite", math.isfinite(train_ppl))
        test("Perplexity on training data is positive", train_ppl > 0)
        # Training data perplexity should be reasonably low
        test("Training perplexity < 100 (model knows its data)", train_ppl < 100)
    else:
        test("calculate_perplexity returns a value (got None)", False)

    # Random text should have higher perplexity
    random_tokens = random.choices(list(set(tokens)), k=50)
    random_ppl = calculate_perplexity(model_3, 3, random_tokens)
    if random_ppl is not None and train_ppl is not None:
        test("Random text has higher perplexity than training",
             random_ppl > train_ppl)
    else:
        test("Can compare perplexities (got None)", False)

    # --- Challenge 5: Comparison ---
    print("\n  📋 Challenge 5: Comparison Lab")

    random.seed(42)
    comparison_results = run_comparison()
    if comparison_results is not None:
        test("Comparison returns results", isinstance(comparison_results, list))
        test("Multiple configurations tested", len(comparison_results) >= 5)
        if len(comparison_results) > 0:
            first = comparison_results[0]
            test("Results have 'config' key", "config" in first)
            test("Results have 'creativity' key", "creativity" in first)
            test("Results have 'perplexity' key", "perplexity" in first)
    else:
        test("run_comparison returns data (got None)", False)

    # --- Results ---
    print()
    print("=" * 60)
    total = passed + failed
    print(f"  🧪 EXPERIMENT RESULTS: {passed}/{total} tests passed")
    print("=" * 60)

    if failed == 0 and passed > 0:
        print("  🧠 LLM SCIENTIST — You understand the machinery behind text generation!")
    elif passed >= 25:
        print("  🔬 Almost there — a few experiments need fine-tuning.")
    elif passed >= 18:
        print("  🧪 Good lab work — the core sampling strategies work.")
    elif passed >= 10:
        print("  📊 Making progress — keep refining those algorithms.")
    else:
        print("  🔍 Getting started — work through each challenge step by step.")
    print()
    print("  Hint available: hint('ngram'), hint('topk'), hint('topp'),")
    print("                  hint('creativity'), hint('perplexity'), hint('compare')")
    print()


# ============================================================
# RUN EVERYTHING
# ============================================================

if __name__ == "__main__":
    run_tests()
