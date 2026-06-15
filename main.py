"""
Main Entry Point - Interactive game menu
"""

import sys
from game_logic import (
    GreedyPlayer, WeightedPlayer, AdaptivePlayer, HumanPlayer
)
from ui import GameUI
from analysis import GameRunner, StatisticsAnalyzer


def display_main_menu():
    """Display the main menu."""
    print("\n" + "="*70)
    print("PRIZE SELECTION GAME - MAIN MENU".center(70))
    print("="*70)
    print("\n1. Play Interactive Game (you vs AI strategy)")
    print("2. Run Strategy Analysis (all comparisons)")
    print("3. Exit")
    print("\n" + "="*70)


def play_human_game():
    """Let the human player play against an AI strategy."""
    print("\n" + "="*70)
    print("CHOOSE YOUR OPPONENT".center(70))
    print("="*70)
    print("\n1. Greedy Player (always takes maximum)")
    print("2. Weighted Player (considers future value)")
    print("3. Adaptive Player (changes strategy by game phase)")
    
    while True:
        choice = input("\nEnter choice (1-3): ").strip()
        
        if choice == '1':
            ai_player = GreedyPlayer("Greedy AI")
            break
        elif choice == '2':
            ai_player = WeightedPlayer("Weighted AI")
            break
        elif choice == '3':
            ai_player = AdaptivePlayer("Adaptive AI")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")
    
    # Ask if human wants to go first
    while True:
        go_first = input("\nDo you want to go first? (yes/no): ").lower().strip()
        if go_first in ['yes', 'y']:
            go_first = 'y'
            break
        elif go_first in ['no', 'n']:
            go_first = 'n'
            break
        else:
            print("Please enter 'yes' or 'no'.")
    
    human = HumanPlayer("You")
    
    if go_first == 'y':
        player1, player2 = human, ai_player
    else:
        player1, player2 = ai_player, human
    
    # Play the game
    ui = GameUI(player1, player2)
    result = ui.play_game()
    
    # Ask to play again
    while True:
        again = input("\nPlay another game? (yes/no): ").lower().strip()
        if again in ['yes', 'y']:
            play_human_game()
            return
        elif again in ['no', 'n']:
            return
        else:
            print("Please enter 'yes' or 'no'.")


def play_ai_game(player1_type: str, player2_type: str = None):
    """DEPRECATED - Use play_human_game() instead."""
    pass


def run_strategy_analysis():
    """Run automated strategy analysis."""
    print("\n" + "="*70)
    print("STRATEGY ANALYSIS - TESTING DIFFERENT STRATEGIES".center(70))
    print("="*70)
    
    num_games = 50
    max_size = 50000
    
    print(f"\nTesting {num_games} games per strategy")
    print(f"Prize list sizes: 10 to {max_size:,} items")
    print(f"Prize values: 1 to 1000")
    print("\nRunning tests...\n")
    
    # Test combinations
    test_cases = [
        (GreedyPlayer("Greedy"), WeightedPlayer("Weighted")),
        (GreedyPlayer("Greedy"), AdaptivePlayer("Adaptive")),
        (WeightedPlayer("Weighted"), AdaptivePlayer("Adaptive")),
    ]
    
    results_summary = []
    
    for player1, player2 in test_cases:
        print(f"\n{'='*70}")
        print(f"Testing: {player1.name} (plays first) vs {player2.name}")
        print(f"{'='*70}")
        
        runner = GameRunner(player1, player2)
        runner.run_multiple_games(num_games, max_list_size=max_size, 
                                 min_list_size=10, adaptive_games=True)
        
        analyzer = StatisticsAnalyzer(runner.get_results())
        analyzer.print_statistics()
        
        winner, advantage = analyzer.get_winner_analysis()
        results_summary.append({
            'player1': player1.name,
            'player2': player2.name,
            'winner': winner,
            'advantage': advantage
        })
    
    # Print summary
    print("\n" + "="*70)
    print("OVERALL STRATEGY RANKING".center(70))
    print("="*70)
    
    for i, result in enumerate(results_summary, 1):
        print(f"\n{i}. {result['player1']} vs {result['player2']}")
        print(f"   Winner: {result['winner']}")
        print(f"   Advantage: {result['advantage']:.2f}%")


def main():
    """Main application loop."""
    while True:
        display_main_menu()
        choice = input("Enter your choice (1-3): ").strip()
        
        if choice == '1':
            play_human_game()
        elif choice == '2':
            run_strategy_analysis()
        elif choice == '3':
            print("\nThanks for playing! Goodbye! 👋\n")
            sys.exit(0)
        else:
            print("\n❌ Invalid choice. Please enter a number from 1 to 3.\n")


if __name__ == "__main__":
    main()
