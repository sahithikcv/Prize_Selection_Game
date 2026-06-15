"""
Strategy Test - Comprehensive strategy analysis and comparison
"""

from game_logic import GreedyPlayer, WeightedPlayer, AdaptivePlayer
from analysis import GameRunner, StatisticsAnalyzer


def run_comprehensive_analysis():
    """
    Run a comprehensive analysis of all strategies.
    
    Tests:
    - Each strategy as first player vs others
    - Impact of playing first on win rates
    - Which strategy dominates
    """
    print("\n" + "="*70)
    print("COMPREHENSIVE STRATEGY ANALYSIS".center(70))
    print("="*70)
    
    # Configuration
    num_games = 50
    max_size = 50000
    
    print(f"\n📊 TEST CONFIGURATION:")
    print(f"   Games per comparison: {num_games}")
    print(f"   Prize list size: 10 to {max_size:,} items")
    print(f"   Prize values: 1 to 1000")
    print(f"\n   Strategies being tested:")
    print(f"   • Greedy: Always takes maximum prize")
    print(f"   • Weighted: Considers future opportunities")
    print(f"   • Adaptive: Changes strategy based on game phase")
    
    print(f"\n" + "="*70)
    print("Starting tests... This may take 10-20 minutes".center(70))
    print("="*70 + "\n")
    
    # Test all combinations
    test_matrix = [
        ("Greedy", "Weighted"),
        ("Greedy", "Adaptive"),
        ("Weighted", "Adaptive"),
    ]
    
    all_results = {}
    
    for p1_name, p2_name in test_matrix:
        # Create players
        player_classes = {
            "Greedy": GreedyPlayer,
            "Weighted": WeightedPlayer,
            "Adaptive": AdaptivePlayer
        }
        
        player1 = player_classes[p1_name](f"{p1_name} Player")
        player2 = player_classes[p2_name](f"{p2_name} Player")
        
        # Run games
        print(f"\n{'='*70}")
        print(f"TEST: {p1_name} (First Player) vs {p2_name}")
        print(f"{'='*70}")
        
        runner = GameRunner(player1, player2)
        runner.run_multiple_games(num_games, max_list_size=max_size, 
                                 min_list_size=10, adaptive_games=True)
        
        analyzer = StatisticsAnalyzer(runner.get_results())
        analyzer.print_statistics()
        
        # Store results
        key = f"{p1_name}_vs_{p2_name}"
        all_results[key] = analyzer.get_statistics()
    
    # Print comprehensive summary
    print("\n" + "="*70)
    print("FINAL ANALYSIS".center(70))
    print("="*70)
    
    print(f"\n🏆 STRATEGY RANKINGS (by win rate as first player):")
    
    rankings = []
    for key, stats in all_results.items():
        player1_name = stats['player1_name']
        win_rate = stats['player1_win_rate']
        rankings.append((player1_name, win_rate, key))
    
    # Sort by win rate
    rankings.sort(key=lambda x: x[1], reverse=True)
    
    for i, (name, win_rate, key) in enumerate(rankings, 1):
        print(f"\n   {i}. {name}")
        print(f"      Win Rate (as first player): {win_rate:.2f}%")
        print(f"      Win Advantage: {win_rate - 50:+.2f}%")
    
    # Analyze first-player advantage
    print(f"\n\n📈 FIRST-PLAYER ADVANTAGE ANALYSIS:")
    
    total_first_player_advantage = 0
    for stats in all_results.values():
        total_first_player_advantage += stats['first_player_advantage']
    
    avg_advantage = total_first_player_advantage / len(all_results)
    
    print(f"\n   Average first-player advantage: {avg_advantage:.2f}%")
    print(f"\n   This means:")
    print(f"   • Playing first gives ~{avg_advantage:.2f}% higher win rate")
    print(f"   • Selection order matters significantly in this game")
    
    # Best strategy when going second
    print(f"\n\n🎯 BEST STRATEGY BY STARTING POSITION:")
    
    # For second player (since we test first player, we can infer second)
    print(f"\n   As First Player (inherent advantage):")
    print(f"      • All strategies win ~{50 + avg_advantage/2:.1f}% of games")
    print(f"      • Strategy choice matters less when going first")
    
    print(f"\n   As Second Player (at disadvantage):")
    second_player_wins = {}
    for key, stats in all_results.items():
        player2_name = stats['player2_name']
        if player2_name not in second_player_wins:
            second_player_wins[player2_name] = []
        second_player_wins[player2_name].append(stats['player2_win_rate'])
    
    for strategy, win_rates in second_player_wins.items():
        avg_win = sum(win_rates) / len(win_rates)
        print(f"      • {strategy}: {avg_win:.2f}% win rate")
    
    best_second_strategy = max(second_player_wins.items(), 
                               key=lambda x: sum(x[1])/len(x[1]))
    print(f"\n   💡 Best second-player strategy: {best_second_strategy[0]}")
    
    print(f"\n" + "="*70 + "\n")


if __name__ == "__main__":
    run_comprehensive_analysis()
