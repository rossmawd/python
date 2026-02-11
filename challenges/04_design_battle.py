"""
╔══════════════════════════════════════════════════════════════╗
║             CHALLENGE 04: DESIGN BATTLE                      ║
║                                                              ║
║   After Lesson 4 — Classes & Object Fundamentals             ║
║   Difficulty: 🔥 Flame → 🌋 Inferno                          ║
║   Time: ~45 minutes                                          ║
╚══════════════════════════════════════════════════════════════╝

Build a card game from scratch using Python classes.

This is a design challenge — you'll practice:
  - Dataclasses for clean data modeling
  - Dunder methods (__len__, __getitem__, __iter__, __repr__, __eq__)
  - Class composition (objects that contain other objects)
  - Encapsulation and method design

You get class skeletons with method signatures. Fill them in.
Test scenarios at the bottom will tell you if your design works.

No peeking at the hints until you've tried for 10 minutes!
"""

from dataclasses import dataclass, field
from typing import Optional
import random


# ============================================================
# HINT SYSTEM
# ============================================================

def hint(section):
    """Reveal hints for a section: 'card', 'deck', 'hand', 'game'"""
    hints = {
        "card": [
            "A dataclass with frozen=True is immutable — perfect for cards.",
            "For __lt__, define a rank order list and compare indices.",
            "RANKS = ['2','3','4','5','6','7','8','9','10','J','Q','K','A']",
        ],
        "deck": [
            "Store cards as a list internally.",
            "SUITS = ['Hearts', 'Diamonds', 'Clubs', 'Spades']",
            "__len__ returns len(self.cards), __getitem__ uses self.cards[index]",
            "random.shuffle() shuffles a list in-place.",
            "draw() should remove and return the top card (.pop())",
        ],
        "hand": [
            "Internally store cards as a list.",
            "For pair detection: count how many times each rank appears.",
            "collections.Counter is your friend for rank counting.",
            "A flush means all cards have the same suit.",
            "A straight means consecutive ranks (use the RANKS index list).",
        ],
        "game": [
            "In __init__, create a Deck, shuffle it, and deal to players.",
            "Use a dict to map player names to Hand objects.",
            "For scoring, assign points: pair=1, two_pair=2, three_of_a_kind=3, etc.",
            "The winner is the player with the highest-scoring hand.",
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
# CONSTANTS
# ============================================================

SUITS = ["Hearts", "Diamonds", "Clubs", "Spades"]
RANKS = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
RANK_VALUES = {rank: i for i, rank in enumerate(RANKS)}


# ============================================================
# PART 1: Card (dataclass)  [🔥 Flame]
# ============================================================
# Create a Card dataclass that:
#   - Has 'suit' (str) and 'rank' (str) fields
#   - Is immutable (frozen=True)
#   - Has a nice string representation: "A♠" or "10♥"
#   - Can be compared by rank (for sorting)
#
# Suit symbols for display (optional but fun):
#   Hearts=♥  Diamonds=♦  Clubs=♣  Spades=♠

SUIT_SYMBOLS = {"Hearts": "♥", "Diamonds": "♦", "Clubs": "♣", "Spades": "♠"}

@dataclass(frozen=True)
class Card:
    suit: str
    rank: str

    # YOUR CODE HERE — Add these dunder methods:

    def __str__(self):
        """Return a pretty representation like 'A♠' or '10♥'."""
        # YOUR CODE HERE
        pass

    def __repr__(self):
        """Return a debug representation like Card('A', 'Spades')."""
        # YOUR CODE HERE
        pass

    def __lt__(self, other):
        """Compare cards by rank value (for sorting)."""
        # YOUR CODE HERE
        pass

    def __eq__(self, other):
        """Two cards are equal if they have the same suit and rank."""
        # Note: dataclass(frozen=True, eq=True) generates this automatically,
        # but implement it yourself for practice!
        # YOUR CODE HERE
        pass

    def __hash__(self):
        """Required for frozen dataclass if you override __eq__."""
        return hash((self.suit, self.rank))


# ============================================================
# PART 2: Deck  [🔥 Flame]
# ============================================================
# Build a Deck class that:
#   - Generates a standard 52-card deck on creation
#   - Supports len(deck), deck[0], and for card in deck
#   - Can be shuffled
#   - Can draw (remove and return) cards from the top
#   - Has a nice repr showing how many cards remain

class Deck:
    def __init__(self):
        """Create a standard 52-card deck."""
        # YOUR CODE HERE — generate all 52 cards
        self.cards = []  # Replace with actual card generation

    def shuffle(self):
        """Shuffle the deck in place. Return self for chaining."""
        # YOUR CODE HERE
        pass

    def draw(self, n=1):
        """Draw n cards from the top of the deck.

        Returns a single Card if n=1, a list of Cards if n>1.
        Raises ValueError if not enough cards remain.
        """
        # YOUR CODE HERE
        pass

    def __len__(self):
        """Return the number of cards remaining."""
        # YOUR CODE HERE
        pass

    def __getitem__(self, index):
        """Allow deck[0], deck[-1], deck[0:5] access."""
        # YOUR CODE HERE
        pass

    def __iter__(self):
        """Allow 'for card in deck' iteration."""
        # YOUR CODE HERE
        pass

    def __repr__(self):
        """Show something like Deck(52 cards)."""
        # YOUR CODE HERE
        pass


# ============================================================
# PART 3: Hand  [🌋 Inferno]
# ============================================================
# Build a Hand class that:
#   - Holds a collection of cards
#   - Can add and remove cards
#   - Can evaluate basic poker-like combinations
#   - Supports len() and iteration
#   - Displays nicely

class Hand:
    def __init__(self, cards=None):
        """Initialize a hand, optionally with a list of cards."""
        # YOUR CODE HERE
        self.cards = list(cards) if cards else []

    def add(self, card):
        """Add a card to the hand."""
        # YOUR CODE HERE
        pass

    def remove(self, card):
        """Remove a specific card from the hand. Raises ValueError if not found."""
        # YOUR CODE HERE
        pass

    def sorted_cards(self):
        """Return cards sorted by rank (ascending)."""
        # YOUR CODE HERE
        pass

    def rank_counts(self):
        """Return a dict mapping each rank to how many times it appears.

        Example: {"A": 2, "K": 1, "7": 2} for a hand with two aces, a king, two 7s
        """
        # YOUR CODE HERE
        pass

    def evaluate(self):
        """Evaluate the hand and return a tuple of (hand_name, score).

        Supported hands (and their scores):
            "High Card"        → 0
            "One Pair"         → 1
            "Two Pair"         → 2
            "Three of a Kind"  → 3
            "Straight"         → 4  (five cards with consecutive ranks)
            "Flush"            → 5  (all cards same suit)
            "Full House"       → 6  (three of a kind + a pair)
            "Four of a Kind"   → 7

        For simplicity, only check these combinations.
        A hand needs at least 5 cards for straight/flush checks.
        """
        # YOUR CODE HERE
        pass

    def __len__(self):
        # YOUR CODE HERE
        pass

    def __iter__(self):
        # YOUR CODE HERE
        pass

    def __repr__(self):
        """Show something like Hand([A♠, K♥, Q♦, J♣, 10♠])."""
        # YOUR CODE HERE
        pass


# ============================================================
# PART 4: Game  [🌋 Inferno]
# ============================================================
# Build a Game class that orchestrates a simple card game:
#   - Creates a deck and shuffles it
#   - Deals a specified number of cards to each player
#   - Evaluates each hand
#   - Determines the winner

class Game:
    def __init__(self, player_names, cards_per_hand=5):
        """Set up the game: create deck, shuffle, deal cards.

        Args:
            player_names: list of player name strings
            cards_per_hand: how many cards each player gets (default 5)

        Raises:
            ValueError: if there aren't enough cards for all players
        """
        # YOUR CODE HERE
        pass

    def show_hands(self):
        """Print each player's hand and its evaluation."""
        # YOUR CODE HERE — print something like:
        # 🃏 Alice: [A♠, K♥, Q♦, J♣, 10♠] → Straight (4 pts)
        # 🃏 Bob:   [2♥, 2♦, 7♣, 7♠, K♥]  → Two Pair (2 pts)
        pass

    def winner(self):
        """Return the name of the player with the best hand.

        In case of a tie, return the first player found with that score.
        """
        # YOUR CODE HERE
        pass

    def play(self):
        """Run the full game: show hands, announce winner."""
        print("\n🎴 " + "=" * 50)
        print("🎴  CARD GAME — Let's play!")
        print("🎴 " + "=" * 50)
        self.show_hands()
        w = self.winner()
        if w:
            print(f"\n  🏆 Winner: {w}!")
        else:
            print("\n  No winner could be determined.")
        print()


# ============================================================
# TEST SCENARIOS
# ============================================================

def run_tests():
    """Run all test scenarios."""
    print("=" * 60)
    print("  🧪 RUNNING TESTS")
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

    # --- Card tests ---
    print("\n  📋 Card Tests:")
    ace_spades = Card("Spades", "A")
    two_hearts = Card("Hearts", "2")
    ace_hearts = Card("Hearts", "A")

    test("Card str shows rank+symbol", "A" in str(ace_spades) and "♠" in str(ace_spades))
    test("Card repr is informative", "Spades" in repr(ace_spades) or "A" in repr(ace_spades))
    test("Ace > Two (comparison)", not ace_spades < two_hearts)
    test("Two < Ace (comparison)", two_hearts < ace_spades)
    test("Same card equals itself", ace_spades == Card("Spades", "A"))
    test("Different cards not equal", ace_spades != two_hearts)

    # --- Deck tests ---
    print("\n  📋 Deck Tests:")
    deck = Deck()
    test("New deck has 52 cards", len(deck) == 52)
    test("Can access first card", deck[0] is not None)
    test("Can iterate deck", sum(1 for _ in deck) == 52)

    deck.shuffle()
    test("Shuffle returns self or None (in-place)", True)  # Just checking no crash

    card = deck.draw()
    test("Draw returns a Card", isinstance(card, Card))
    test("After draw, deck has 51", len(deck) == 51)

    hand_cards = deck.draw(5)
    test("Draw 5 returns a list", isinstance(hand_cards, list) and len(hand_cards) == 5)
    test("After draw 5, deck has 46", len(deck) == 46)

    test("Deck repr shows count", "46" in repr(deck))

    # --- Hand tests ---
    print("\n  📋 Hand Tests:")
    hand = Hand()
    hand.add(Card("Spades", "A"))
    hand.add(Card("Hearts", "A"))
    hand.add(Card("Diamonds", "K"))
    hand.add(Card("Clubs", "7"))
    hand.add(Card("Spades", "7"))

    test("Hand has 5 cards", len(hand) == 5)
    test("Can iterate hand", sum(1 for _ in hand) == 5)

    counts = hand.rank_counts()
    test("Rank counts work", counts is not None and counts.get("A") == 2)
    test("Rank counts show 7s", counts is not None and counts.get("7") == 2)

    evaluation = hand.evaluate()
    test("Evaluates to Two Pair", evaluation is not None and evaluation[0] == "Two Pair")

    # Test a three-of-a-kind hand
    trips_hand = Hand([
        Card("Spades", "Q"),
        Card("Hearts", "Q"),
        Card("Diamonds", "Q"),
        Card("Clubs", "3"),
        Card("Spades", "8"),
    ])
    eval_trips = trips_hand.evaluate()
    test("Three queens = Three of a Kind",
         eval_trips is not None and eval_trips[0] == "Three of a Kind")

    # Test a flush
    flush_hand = Hand([
        Card("Hearts", "2"),
        Card("Hearts", "5"),
        Card("Hearts", "9"),
        Card("Hearts", "J"),
        Card("Hearts", "A"),
    ])
    eval_flush = flush_hand.evaluate()
    test("All hearts = Flush", eval_flush is not None and eval_flush[0] == "Flush")

    # --- Game test ---
    print("\n  📋 Game Tests:")
    try:
        game = Game(["Alice", "Bob", "Charlie"])
        test("Game created with 3 players", game is not None)

        w = game.winner()
        test("Winner is one of the players", w in ["Alice", "Bob", "Charlie"])

    except Exception as e:
        test(f"Game should not crash (got: {e})", False)

    # --- Results ---
    print()
    print("=" * 60)
    total = passed + failed
    print(f"  🧪 TEST RESULTS: {passed}/{total} passed")
    print("=" * 60)

    if failed == 0 and passed > 0:
        print("  🎴 PERFECT — Your card game design is solid!")
    elif passed >= 15:
        print("  🃏 Almost there — a few edge cases to handle.")
    elif passed >= 10:
        print("  ♠ Good progress — the core is working.")
    else:
        print("  ♣ Keep building — check hint('card'), hint('deck'), etc.")
    print()


# ============================================================
# RUN EVERYTHING
# ============================================================

if __name__ == "__main__":
    run_tests()

    # Uncomment this to play a full game once your classes work:
    # game = Game(["Alice", "Bob", "Charlie", "Dave"])
    # game.play()
