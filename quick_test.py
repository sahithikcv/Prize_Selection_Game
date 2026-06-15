"""
Quick Test - Fast verification that everything works
"""

from game_logic import GreedyPlayer, WeightedPlayer, AdaptivePlayer, HumanPlayer, Game
from ui import GameUI
from analysis import GameRunner, StatisticsAnalyzer


def quick_test():
    """Quick test to verify everything works."""
    print("\n" + "="*70)
    print("QUICK TEST - Verifying System".center(70))
    print("="*70)
    
    # Test 1: Game mechanics
    print("\n1. Testing game mechanics...")
    prizes = [10, 50, 100, 25, 200]
    game = Game(prizes)
    print(f"   ✓ Created game with {len(prizes)} prizes")
    print(f"   ✓ Available prizes: {game.get_available_prizes()}")
    
    # Test 2: Players
    print("\n2. Testing player strategies...")
    greedy = GreedyPlayer("Greedy")
    weighted = WeightedPlayer("Weighted")
    adaptive = AdaptivePlayer("Adaptive")
    print(f"   ✓ Created Greedy Player")
    print(f"   ✓ Created Weighted Player")
    print(f"   ✓ Created Adaptive Player")
    
    # Test 3: Run a few games
    print("\n3. Running quick game series (5 games)...")
    runner = GameRunner(greedy, weighted)
    
    for i in range(5):
        test_prizes = [10, 50, 100, 25, 200, 75, 150]
        runner.play_single_game(test_prizes)
        print(f"   ✓ Game {i+1} completed")
    
    # Test 4: Analysis
    print("\n4. Testing analysis...")
    analyzer = StatisticsAnalyzer(runner.get_results())
    stats = analyzer.get_statistics()
    print(f"   ✓ Total games: {stats['total_games']}")
    print(f"   ✓ Greedy wins: {stats['player1_wins']}")
    print(f"   ✓ Weighted wins: {stats['player2_wins']}")
    
    # Test 5: Statistics output
    print("\n5. Testing statistics output...")
    winner, advantage = analyzer.get_winner_analysis()
    print(f"   ✓ Winner: {winner}")
    print(f"   ✓ Advantage: {advantage:.2f}%")
    
    print("\n" + "="*70)
    print("✅ ALL TESTS PASSED - System is working correctly!".center(70))
    print("="*70)
    print("\nYou can now run:")
    print("  • python main.py          - Interactive game menu")
    print("  • python strategy_test.py - Full strategy analysis")
    print("\n")


if __name__ == "__main__":
    quick_test()
