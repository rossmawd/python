"""
╔══════════════════════════════════════════════════════════════╗
║        CHALLENGE 08: PROMPT LAB EXTENSIONS                    ║
║                                                              ║
║   After Lesson 8 — Capstone: Mini Prompt Lab                 ║
║   Difficulty: 🔥 Flame → 🌋 Inferno                          ║
║   Time: ~45 minutes (pick 1-3 extensions)                    ║
╚══════════════════════════════════════════════════════════════╝

Three choose-your-own-adventure extensions to the Mini Prompt Lab
you built in Lesson 8. Pick the one that excites you most — or
do all three if you're feeling unstoppable.

These are capstone-level challenges. Each one touches multiple
concepts from across all 8 lessons: data structures, classes,
file I/O, string processing, and algorithmic thinking. This is
where everything comes together.

No external dependencies. Standard library only. Pure Python muscle.

Extensions:
  A. Text Similarity — Jaccard + cosine similarity (bag-of-words)
  B. Prompt Optimizer — Try template variations, score by key term coverage
  C. State Persistence — Import/export PromptLab state to JSON

Pick one. Or pick all three. They're independent.
"""

import json
import math
import re
import os
from collections import Counter
from pathlib import Path


# ============================================================
# HINT SYSTEM
# ============================================================

def hint(section):
    """Reveal hints: 'similarity', 'optimizer', 'persistence'"""
    hints = {
        "similarity": [
            "Jaccard similarity = |A intersect B| / |A union B| where A,B are sets of words.",
            "For cosine similarity, build a bag-of-words vector for each text.",
            "The 'vocabulary' is the union of all unique words from both texts.",
            "Cosine = dot_product(v1, v2) / (magnitude(v1) * magnitude(v2))",
            "magnitude = sqrt(sum(x^2 for x in vector))",
            "Use Counter to build word frequency vectors easily.",
        ],
        "optimizer": [
            "Template variations: try reordering sections, changing intro phrases.",
            "Coverage score = (key terms found in output) / (total key terms).",
            "Generate multiple prompts from each template, score each one.",
            "Use string methods like .format() or f-strings for templates.",
            "Track which template+params combo gives the best coverage.",
        ],
        "persistence": [
            "json.dumps() with a custom default= function for non-serializable types.",
            "For classes, convert to dicts: {'__class__': 'ClassName', 'data': {...}}",
            "For loading, check '__class__' keys and reconstruct objects.",
            "Handle Path objects by converting to strings.",
            "Add a version field so you can handle format changes later.",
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
# SHARED: Simple text utilities (from Lessons 2, 7, and 8)
# ============================================================

def tokenize_simple(text):
    """Basic tokenizer: lowercase, split on non-alpha, remove empties."""
    return [w for w in re.findall(r'[a-zA-Z]+', text.lower()) if len(w) > 0]


def word_frequencies(tokens):
    """Return a Counter of word frequencies."""
    return Counter(tokens)


# ============================================================
# SAMPLE DATA — Used by all three extensions
# ============================================================

SAMPLE_TEXTS = {
    "ai_intro": (
        "Artificial intelligence is transforming how we work, learn, and create. "
        "Machine learning models can now understand natural language, generate text, "
        "recognize images, and even write code. Large language models like GPT and "
        "Claude represent a new paradigm in AI, capable of reasoning about complex "
        "problems and generating human-like responses."
    ),
    "ai_ethics": (
        "The rapid advancement of artificial intelligence raises important ethical "
        "questions. How do we ensure AI systems are fair and unbiased? Who is "
        "responsible when an AI makes a mistake? As language models become more "
        "powerful, we must consider the implications for privacy, employment, and "
        "the nature of creative work itself."
    ),
    "python_intro": (
        "Python is a versatile programming language used in web development, data "
        "science, artificial intelligence, and automation. Its clean syntax and rich "
        "ecosystem of libraries make it an ideal choice for beginners and experts "
        "alike. Python powers everything from simple scripts to complex machine "
        "learning pipelines."
    ),
    "cooking_pasta": (
        "To cook perfect pasta, bring a large pot of salted water to a rolling boil. "
        "Add the pasta and stir occasionally to prevent sticking. Cook until al dente, "
        "which means the pasta should be tender but still firm when bitten. Reserve "
        "some pasta water before draining, as the starchy water helps bind sauces."
    ),
    "space_exploration": (
        "Space exploration continues to push the boundaries of human achievement. "
        "Recent missions to Mars have revealed new insights about the planet's "
        "geology and potential for past life. Private companies are now developing "
        "reusable rockets, making space travel more accessible and affordable than "
        "ever before."
    ),
}

SAMPLE_PROMPT_TEMPLATES = [
    "Summarize the following text in 3 bullet points:\n\n{text}",
    "Based on the text below, identify the key themes and concepts:\n\n{text}",
    "You are an expert analyst. Read the following and provide insights:\n\n{text}",
    "Extract the most important facts from this passage:\n\n{text}",
    "Rewrite the following text for a general audience:\n\n{text}",
]


# ════════════════════════════════════════════════════════════════
#  EXTENSION A: TEXT SIMILARITY  [🔥 Flame]
# ════════════════════════════════════════════════════════════════
# Build two similarity measures and use them to find related texts.
#
# This is genuinely useful in LLM workflows:
#   - Deduplication of training data
#   - Finding relevant context for RAG (Retrieval Augmented Generation)
#   - Measuring prompt-output alignment

def jaccard_similarity(text_a, text_b):
    """Calculate Jaccard similarity between two texts.

    Jaccard similarity = |A ∩ B| / |A ∪ B|
    where A and B are SETS of unique words (lowercased).

    Args:
        text_a: First text string
        text_b: Second text string

    Returns:
        Float between 0.0 (no overlap) and 1.0 (identical word sets)
    """
    # YOUR CODE HERE
    pass


def build_bow_vector(tokens, vocabulary):
    """Build a bag-of-words frequency vector for a token list.

    Args:
        tokens: List of string tokens
        vocabulary: Sorted list of all unique words (the shared vocab)

    Returns:
        List of ints: frequency of each vocabulary word in tokens.
        The vector has len(vocabulary) elements.
    """
    # YOUR CODE HERE
    pass


def cosine_similarity(text_a, text_b):
    """Calculate cosine similarity between two texts using bag-of-words vectors.

    Steps:
        1. Tokenize both texts
        2. Build a shared vocabulary (union of unique words, sorted)
        3. Build bag-of-words vectors for each text
        4. Compute cosine similarity:
           cos(A, B) = (A . B) / (|A| * |B|)
           where A . B = sum(a_i * b_i), |A| = sqrt(sum(a_i^2))

    Args:
        text_a: First text string
        text_b: Second text string

    Returns:
        Float between 0.0 (completely different) and 1.0 (identical distribution)
    """
    # YOUR CODE HERE
    pass


def find_most_similar(query_text, corpus, similarity_fn=cosine_similarity, top_n=3):
    """Find the most similar texts in a corpus to a query text.

    Args:
        query_text: The text to find matches for
        corpus: Dict of {name: text_string}
        similarity_fn: Function that takes (text_a, text_b) and returns float
        top_n: Number of top results to return

    Returns:
        List of (name, similarity_score) tuples, sorted by score descending.
    """
    # YOUR CODE HERE
    pass


def build_similarity_matrix(corpus, similarity_fn=cosine_similarity):
    """Build a pairwise similarity matrix for all texts in a corpus.

    Args:
        corpus: Dict of {name: text_string}
        similarity_fn: Similarity function to use

    Returns:
        Dict of dicts: {name_a: {name_b: similarity, ...}, ...}
    """
    # YOUR CODE HERE
    pass


def print_similarity_matrix(matrix, names):
    """Pretty-print a similarity matrix.

    Args:
        matrix: Output from build_similarity_matrix
        names: List of text names (in display order)
    """
    # YOUR CODE HERE
    #
    # Suggested format:
    #                  ai_intro  ai_ethics  python    cooking   space
    #   ai_intro       1.000     0.432      0.351     0.087     0.198
    #   ai_ethics      0.432     1.000      0.289     0.056     0.134
    #   ...
    pass


# ════════════════════════════════════════════════════════════════
#  EXTENSION B: PROMPT OPTIMIZER  [🌋 Inferno]
# ════════════════════════════════════════════════════════════════
# Build a system that tries different prompt template variations
# and scores them by how well they cover key terms.
#
# In real LLM work, prompt engineering is often trial-and-error.
# This automates the "try different wordings" part.

def extract_key_terms(text, top_n=10, min_length=4):
    """Extract the most important terms from a text.

    "Important" = most frequent, excluding very short words.

    Args:
        text: Input text string
        top_n: Number of top terms to extract
        min_length: Minimum word length to consider

    Returns:
        List of (word, frequency) tuples, sorted by frequency descending.
    """
    # YOUR CODE HERE
    pass


def score_prompt_coverage(prompt_text, key_terms):
    """Score how well a prompt covers a list of key terms.

    Coverage = (number of key terms found in prompt) / (total key terms)

    Args:
        prompt_text: The generated prompt string
        key_terms: List of (word, frequency) tuples from extract_key_terms

    Returns:
        Dict with:
        {
            "coverage": float (0.0 to 1.0),
            "found_terms": list of terms found in the prompt,
            "missing_terms": list of terms NOT found in the prompt,
        }
    """
    # YOUR CODE HERE
    pass


def generate_prompt_variations(text, templates=None, n_variations=3):
    """Generate multiple prompt variations for a given text.

    For each template, create variations by:
        - Using the full text
        - Using only the first half
        - Using only the second half
        - Using a summary (first and last sentences)

    Args:
        text: Input text to create prompts for
        templates: List of template strings with {text} placeholder.
                   Defaults to SAMPLE_PROMPT_TEMPLATES if not provided.
        n_variations: Number of text variations per template

    Returns:
        List of dicts:
        [
            {
                "template_index": int,
                "variation": str (description like "full", "first_half", etc.),
                "prompt": str (the filled-in prompt),
            },
            ...
        ]
    """
    # YOUR CODE HERE
    pass


def optimize_prompts(text, templates=None, top_n=5):
    """Find the best prompt+variation combos for a given text.

    Steps:
        1. Extract key terms from the input text
        2. Generate all prompt variations
        3. Score each variation by key term coverage
        4. Return the top N scored prompts

    Args:
        text: Input text
        templates: Optional list of template strings
        top_n: Number of top results to return

    Returns:
        List of dicts (top N by coverage score):
        [
            {
                "rank": int,
                "template_index": int,
                "variation": str,
                "coverage": float,
                "found_terms": list,
                "missing_terms": list,
                "prompt_preview": str (first 100 chars of the prompt),
            },
            ...
        ]
    """
    # YOUR CODE HERE
    pass


# ════════════════════════════════════════════════════════════════
#  EXTENSION C: STATE PERSISTENCE  [🔥 Flame → 🌋 Inferno]
# ════════════════════════════════════════════════════════════════
# Add import/export to save and load PromptLab state as JSON.
#
# This is how real tools work: you save your work, come back later,
# and pick up where you left off.

class PromptLabState:
    """Represents the state of a Mini Prompt Lab session.

    This is a simplified version of what you built in Lesson 8.
    It stores texts, analysis results, and generated prompts.
    """

    VERSION = "1.0"

    def __init__(self):
        self.texts = {}          # name -> raw text
        self.analyses = {}       # name -> analysis dict (word counts, etc.)
        self.prompts = []        # list of generated prompt strings
        self.metadata = {
            "version": self.VERSION,
            "created_at": None,
            "last_modified": None,
        }

    def add_text(self, name, text):
        """Add a text to the lab."""
        self.texts[name] = text
        self._update_timestamp()

    def analyze_text(self, name):
        """Run basic analysis on a stored text.

        Analysis includes:
            - word_count: total words
            - unique_words: number of unique words
            - top_words: list of (word, count) for top 10 words
            - avg_word_length: average word length
            - sentence_count: number of sentences (split on .!?)
        """
        if name not in self.texts:
            raise KeyError(f"Text '{name}' not found. Add it first with add_text().")

        tokens = tokenize_simple(self.texts[name])
        freq = word_frequencies(tokens)

        self.analyses[name] = {
            "word_count": len(tokens),
            "unique_words": len(set(tokens)),
            "top_words": freq.most_common(10),
            "avg_word_length": sum(len(t) for t in tokens) / max(len(tokens), 1),
            "sentence_count": len(re.split(r'[.!?]+', self.texts[name].strip())),
        }
        self._update_timestamp()
        return self.analyses[name]

    def add_prompt(self, prompt):
        """Add a generated prompt."""
        self.prompts.append(prompt)
        self._update_timestamp()

    def _update_timestamp(self):
        """Update the last_modified timestamp."""
        from datetime import datetime
        now = datetime.now().isoformat()
        if self.metadata["created_at"] is None:
            self.metadata["created_at"] = now
        self.metadata["last_modified"] = now

    def summary(self):
        """Return a summary string of the current state."""
        lines = [
            "=== PromptLab State ===",
            f"  Version: {self.metadata['version']}",
            f"  Created: {self.metadata.get('created_at', 'N/A')}",
            f"  Modified: {self.metadata.get('last_modified', 'N/A')}",
            f"  Texts: {len(self.texts)}",
            f"  Analyses: {len(self.analyses)}",
            f"  Prompts: {len(self.prompts)}",
        ]
        if self.texts:
            lines.append("  Text names: " + ", ".join(self.texts.keys()))
        return "\n".join(lines)


# --- Your challenge: implement these three functions ---

def export_state(state, filepath):
    """Export a PromptLabState to a JSON file.

    Must handle:
        - All basic types (str, int, float, bool, None)
        - Lists and dicts
        - Tuples (serialize as lists, but mark them so they can be restored)
        - Counter objects (serialize as regular dicts)
        - The metadata dict

    The JSON should be human-readable (indented) and include a format
    version so you can evolve the format later.

    Args:
        state: PromptLabState instance
        filepath: Path to write the JSON file

    File format suggestion:
    {
        "format_version": "1.0",
        "metadata": { ... },
        "texts": { ... },
        "analyses": { ... },
        "prompts": [ ... ]
    }
    """
    # YOUR CODE HERE
    pass


def import_state(filepath):
    """Import a PromptLabState from a JSON file.

    Must reconstruct:
        - All basic types
        - Tuples (if they were marked during export)
        - Counter objects (if needed for analyses)
        - The full PromptLabState object

    Args:
        filepath: Path to the JSON file

    Returns:
        PromptLabState instance with all data restored.

    Raises:
        FileNotFoundError: if the file doesn't exist
        ValueError: if the JSON format is invalid or version is unsupported
    """
    # YOUR CODE HERE
    pass


def merge_states(state_a, state_b):
    """Merge two PromptLabState instances into a new one.

    Rules:
        - Texts: union of both (state_b overwrites state_a on conflicts)
        - Analyses: union of both (state_b overwrites on conflicts)
        - Prompts: concatenated (state_a's prompts first, then state_b's)
        - Metadata: use the most recent timestamps

    Args:
        state_a: First PromptLabState
        state_b: Second PromptLabState

    Returns:
        New PromptLabState with merged data.
    """
    # YOUR CODE HERE
    pass


# ============================================================
# TEST SUITE
# ============================================================

def run_tests():
    """Run tests for all three extensions."""
    print("=" * 60)
    print("  🧪 PROMPT LAB EXTENSION TESTS")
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

    # ===== EXTENSION A TESTS =====
    print("\n  📋 Extension A: Text Similarity")

    # Jaccard
    j_same = jaccard_similarity("the cat sat on the mat", "the cat sat on the mat")
    if j_same is not None:
        test("Jaccard: identical texts = 1.0", abs(j_same - 1.0) < 0.01)
    else:
        test("jaccard_similarity returns value (got None)", False)

    j_diff = jaccard_similarity("the cat sat on the mat", "quantum physics is fascinating")
    if j_diff is not None:
        test("Jaccard: unrelated texts score low", j_diff < 0.2)
    else:
        test("jaccard_similarity handles different texts (got None)", False)

    j_partial = jaccard_similarity(SAMPLE_TEXTS["ai_intro"], SAMPLE_TEXTS["ai_ethics"])
    if j_partial is not None:
        test("Jaccard: related AI texts have moderate similarity",
             0.1 < j_partial < 0.9)
    else:
        test("jaccard_similarity on related texts (got None)", False)

    # Cosine
    c_same = cosine_similarity("the cat sat on the mat", "the cat sat on the mat")
    if c_same is not None:
        test("Cosine: identical texts = 1.0", abs(c_same - 1.0) < 0.01)
    else:
        test("cosine_similarity returns value (got None)", False)

    c_diff = cosine_similarity("the cat sat on the mat", "quantum physics is fascinating")
    if c_diff is not None:
        test("Cosine: unrelated texts score low", c_diff < 0.3)
    else:
        test("cosine_similarity handles different texts (got None)", False)

    c_related = cosine_similarity(SAMPLE_TEXTS["ai_intro"], SAMPLE_TEXTS["python_intro"])
    if c_related is not None:
        test("Cosine: AI + Python texts have some overlap", c_related > 0.05)
    else:
        test("cosine_similarity on related texts (got None)", False)

    # find_most_similar
    similar = find_most_similar(SAMPLE_TEXTS["ai_intro"], SAMPLE_TEXTS)
    if similar is not None:
        test("find_most_similar returns a list", isinstance(similar, list))
        if len(similar) > 0:
            test("Results are (name, score) tuples",
                 len(similar[0]) == 2 and isinstance(similar[0][1], float))
            test("Most similar to ai_intro is ai_ethics or python (AI topics)",
                 similar[0][0] in ["ai_ethics", "python_intro", "ai_intro"])
    else:
        test("find_most_similar returns data (got None)", False)

    # Similarity matrix
    matrix = build_similarity_matrix(SAMPLE_TEXTS)
    if matrix is not None:
        test("Similarity matrix is a dict", isinstance(matrix, dict))
        test("Matrix has all texts", len(matrix) == len(SAMPLE_TEXTS))
        # Self-similarity should be 1.0
        first_key = list(SAMPLE_TEXTS.keys())[0]
        if first_key in matrix and first_key in matrix[first_key]:
            test("Self-similarity is 1.0",
                 abs(matrix[first_key][first_key] - 1.0) < 0.01)
    else:
        test("build_similarity_matrix returns data (got None)", False)

    # ===== EXTENSION B TESTS =====
    print("\n  📋 Extension B: Prompt Optimizer")

    key_terms = extract_key_terms(SAMPLE_TEXTS["ai_intro"], top_n=5)
    if key_terms is not None:
        test("extract_key_terms returns a list", isinstance(key_terms, list))
        test("Returns requested count", len(key_terms) <= 5)
        if len(key_terms) > 0:
            test("Terms are (word, freq) tuples",
                 isinstance(key_terms[0], tuple) and len(key_terms[0]) == 2)
            # "language" or "models" or "artificial" should be a key term
            term_words = [t[0] for t in key_terms]
            test("Identifies relevant terms",
                 any(w in term_words for w in
                     ["language", "models", "artificial", "intelligence", "learning"]))
    else:
        test("extract_key_terms returns data (got None)", False)

    # Score prompt coverage
    if key_terms:
        test_prompt = "This prompt discusses artificial intelligence and language models."
        coverage = score_prompt_coverage(test_prompt, key_terms)
        if coverage is not None:
            test("score_prompt_coverage returns a dict", isinstance(coverage, dict))
            test("Coverage has 'coverage' key", "coverage" in coverage)
            test("Coverage has 'found_terms' key", "found_terms" in coverage)
            test("Coverage score is between 0 and 1",
                 0.0 <= coverage.get("coverage", -1) <= 1.0)
        else:
            test("score_prompt_coverage returns data (got None)", False)

    # Generate variations
    variations = generate_prompt_variations(SAMPLE_TEXTS["ai_intro"])
    if variations is not None:
        test("generate_prompt_variations returns a list", isinstance(variations, list))
        test("Multiple variations generated", len(variations) >= 3)
        if len(variations) > 0:
            first_var = variations[0]
            test("Variation has 'prompt' key", "prompt" in first_var)
            test("Variation has 'variation' key", "variation" in first_var)
    else:
        test("generate_prompt_variations returns data (got None)", False)

    # Optimize
    optimized = optimize_prompts(SAMPLE_TEXTS["ai_intro"], top_n=3)
    if optimized is not None:
        test("optimize_prompts returns a list", isinstance(optimized, list))
        test("Returns top N results", len(optimized) <= 3)
        if len(optimized) > 0:
            test("Results have 'coverage' key", "coverage" in optimized[0])
            test("Results have 'rank' key", "rank" in optimized[0])
            # Top result should have decent coverage
            test("Top result has reasonable coverage",
                 optimized[0].get("coverage", 0) > 0.3)
    else:
        test("optimize_prompts returns data (got None)", False)

    # ===== EXTENSION C TESTS =====
    print("\n  📋 Extension C: State Persistence")

    # Create a test state
    state = PromptLabState()
    state.add_text("ai_intro", SAMPLE_TEXTS["ai_intro"])
    state.add_text("cooking", SAMPLE_TEXTS["cooking_pasta"])
    state.analyze_text("ai_intro")
    state.add_prompt("Summarize the AI text in 3 bullets")
    state.add_prompt("What are the key themes?")

    test_path = Path("test_prompt_lab_state.json")

    # Export
    try:
        export_state(state, test_path)
        test("Export creates a file", test_path.exists())

        if test_path.exists():
            with open(test_path) as f:
                raw = json.load(f)
            test("Export creates valid JSON", isinstance(raw, dict))
            test("Export includes texts", "texts" in raw)
            test("Export includes analyses", "analyses" in raw)
            test("Export includes prompts", "prompts" in raw)
            test("Export includes metadata", "metadata" in raw)
    except Exception as e:
        test(f"export_state works (got: {e})", False)

    # Import
    try:
        loaded = import_state(test_path)
        if loaded is not None:
            test("Import returns PromptLabState", isinstance(loaded, PromptLabState))
            test("Imported texts match", loaded.texts == state.texts)
            test("Imported prompts match", loaded.prompts == state.prompts)
            test("Imported metadata preserved",
                 loaded.metadata.get("version") == state.metadata.get("version"))

            # Check analysis was restored
            if "ai_intro" in loaded.analyses:
                test("Analysis word_count preserved",
                     loaded.analyses["ai_intro"]["word_count"] ==
                     state.analyses["ai_intro"]["word_count"])
                # Check top_words tuples were restored
                original_top = state.analyses["ai_intro"]["top_words"]
                loaded_top = loaded.analyses["ai_intro"]["top_words"]
                test("Analysis top_words structure preserved",
                     len(loaded_top) == len(original_top))
            else:
                test("Analysis restored for ai_intro", False)
        else:
            test("import_state returns data (got None)", False)
    except Exception as e:
        test(f"import_state works (got: {e})", False)

    # Import nonexistent file
    try:
        import_state("nonexistent_file_abc123.json")
        test("Import raises FileNotFoundError for missing file", False)
    except FileNotFoundError:
        test("Import raises FileNotFoundError for missing file", True)
    except Exception as e:
        test(f"Import raises correct error type (got: {type(e).__name__})", False)

    # Merge
    state_b = PromptLabState()
    state_b.add_text("space", SAMPLE_TEXTS["space_exploration"])
    state_b.add_text("ai_intro", "OVERWRITTEN AI TEXT")  # Should overwrite
    state_b.add_prompt("New prompt from state B")

    merged = merge_states(state, state_b)
    if merged is not None:
        test("Merge returns PromptLabState", isinstance(merged, PromptLabState))
        test("Merge has texts from both states",
             "cooking" in merged.texts and "space" in merged.texts)
        test("Merge: state_b overwrites conflicts",
             merged.texts.get("ai_intro") == "OVERWRITTEN AI TEXT")
        test("Merge: prompts concatenated",
             len(merged.prompts) == len(state.prompts) + len(state_b.prompts))
    else:
        test("merge_states returns data (got None)", False)

    # Cleanup
    try:
        test_path.unlink(missing_ok=True)
    except Exception:
        pass

    # --- Results ---
    print()
    print("=" * 60)
    total = passed + failed
    print(f"  🧪 EXTENSION RESULTS: {passed}/{total} tests passed")
    print("=" * 60)

    if failed == 0 and passed > 0:
        print("  🎓 CAPSTONE CHAMPION — You've mastered Python fundamentals!")
        print("     You're ready to build real LLM tools. Go forth and create.")
    elif passed >= 30:
        print("  🏗  Almost there — a few extensions need finishing touches.")
    elif passed >= 20:
        print("  🔨 Solid work — most extensions are functional.")
    elif passed >= 10:
        print("  🧱 Good foundation — keep building out the extensions.")
    else:
        print("  📐 Getting started — pick one extension and focus on it.")
    print()
    print("  Hint available: hint('similarity'), hint('optimizer'), hint('persistence')")
    print()


# ============================================================
# DEMO — Run this after implementing to see everything in action
# ============================================================

def run_demo():
    """Run a demo of all three extensions (requires implementation)."""
    print()
    print("=" * 60)
    print("  🎪 PROMPT LAB EXTENSIONS — Demo")
    print("=" * 60)

    # --- Extension A Demo ---
    print("\n  --- Extension A: Text Similarity ---\n")

    print("  Finding texts most similar to 'ai_intro':")
    results = find_most_similar(SAMPLE_TEXTS["ai_intro"], SAMPLE_TEXTS)
    if results:
        for name, score in results:
            print(f"    {name:20s} — similarity: {score:.3f}")
    else:
        print("    (implement find_most_similar to see results)")

    print("\n  Pairwise Similarity Matrix:")
    matrix = build_similarity_matrix(SAMPLE_TEXTS)
    if matrix:
        print_similarity_matrix(matrix, list(SAMPLE_TEXTS.keys()))
    else:
        print("    (implement build_similarity_matrix to see results)")

    # --- Extension B Demo ---
    print("\n  --- Extension B: Prompt Optimizer ---\n")

    print("  Optimizing prompts for 'ai_intro' text:")
    optimized = optimize_prompts(SAMPLE_TEXTS["ai_intro"], top_n=3)
    if optimized:
        for result in optimized:
            print(f"    #{result['rank']} Coverage: {result['coverage']:.1%}")
            print(f"       Variation: {result['variation']}")
            print(f"       Preview: {result['prompt_preview'][:80]}...")
            print()
    else:
        print("    (implement optimize_prompts to see results)")

    # --- Extension C Demo ---
    print("\n  --- Extension C: State Persistence ---\n")

    state = PromptLabState()
    for name, text in list(SAMPLE_TEXTS.items())[:3]:
        state.add_text(name, text)
        state.analyze_text(name)
    state.add_prompt("Summarize the key themes across all texts")

    demo_path = Path("demo_state.json")
    export_state(state, demo_path)
    if demo_path.exists():
        print(f"  Exported state to {demo_path}")
        loaded = import_state(demo_path)
        if loaded:
            print(f"  Loaded state back:")
            print(f"  {loaded.summary()}")
        demo_path.unlink(missing_ok=True)
    else:
        print("  (implement export_state to see results)")

    print()
    print("  🎓 Demo complete! You've built real LLM-workflow tools.")
    print()


# ============================================================
# RUN EVERYTHING
# ============================================================

if __name__ == "__main__":
    run_tests()

    # Uncomment to run the demo after implementing:
    # run_demo()
