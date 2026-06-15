"""
Quick demo of the new random prize generation feature
"""

from game_logic import Game, GreedyPlayer, HumanPlayer
from ui import GameUI

# Create a game with random prizes
print("\n" + "="*80)
print("DEMO: Random Prize Generation & Live List Display")
print("="*80)

# Generate random prizes
import random
prizes = [random.randint(10, 500) for _ in range(12)]
print(f"\n📦 Generated 12 random prizes:")
print(f"   {' '.join(str(p).rjust(5) for p in prizes)}")
print(f"   Total Value: {sum(prizes)}")

# Create players
player1 = GreedyPlayer("Greedy Bot")
player2 = GreedyPlayer("Smart Bot")

# Play game with the generated prizes
print("\n" + "="*80)
print("Starting game with random prizes - Watch the remaining list shrink!")
print("="*80)

ui = GameUI(player1, player2, prize_list=prizes)
result = ui.play_game()

# Show results
print("\n✅ DEMO COMPLETE!")
print(f"Winner: {result.winner} ({result.player1_score} vs {result.player2_score})")
print("\nFEATURES DEMONSTRATED:")
print("  ✓ Random prize generation with selectable size (5-100)")
print("  ✓ Live remaining list display during each turn")
print("  ✓ Smart list formatting (shows all if ≤15, else first 5 + count + last 5)")
print("  ✓ Clear LEFT/RIGHT choice indicators")
print()
