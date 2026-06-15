"""
Statistics - Analysis and visualization of game results
"""

from typing import List, Dict, Tuple
from game_logic import GameResult


class StatisticsAnalyzer:
    """
    Analyzes game results to determine strategy performance.
    
    Calculates win rates, score differences, first-player advantage,
    and other metrics to compare player strategies.
    """
    
    def __init__(self, results: List[GameResult]):
        """
        Initialize with game results.
        
        Args:
            results: List of GameResult objects from multiple games
        """
        self.results = results
    
    def get_statistics(self) -> Dict:
        """
        Calculate comprehensive statistics across all games.
        
        Returns:
            Dictionary with detailed statistics
        """
        if not self.results:
            return {}
        
        # Calculate win counts
        p1_wins = sum(1 for r in self.results if r.player1_score > r.player2_score)
        p2_wins = sum(1 for r in self.results if r.player2_score > r.player1_score)
        draws = sum(1 for r in self.results if r.player1_score == r.player2_score)
        
        # Calculate scores
        p1_total_score = sum(r.player1_score for r in self.results)
        p2_total_score = sum(r.player2_score for r in self.results)
        
        p1_avg_score = p1_total_score / len(self.results)
        p2_avg_score = p2_total_score / len(self.results)
        
        # Calculate margins
        avg_margin = sum(r.margin for r in self.results) / len(self.results)
        
        # First-player advantage
        first_player_advantage = ((p1_wins - p2_wins) / len(self.results)) * 100
        
        # Average margin per game
        margins = [abs(r.margin) for r in self.results]
        avg_abs_margin = sum(margins) / len(margins) if margins else 0
        
        return {
            'total_games': len(self.results),
            'player1_name': self.results[0].player1_name if self.results else "Player 1",
            'player2_name': self.results[0].player2_name if self.results else "Player 2",
            'player1_wins': p1_wins,
            'player2_wins': p2_wins,
            'draws': draws,
            'player1_win_rate': (p1_wins / len(self.results)) * 100,
            'player2_win_rate': (p2_wins / len(self.results)) * 100,
            'draw_rate': (draws / len(self.results)) * 100,
            'player1_total_score': p1_total_score,
            'player2_total_score': p2_total_score,
            'player1_avg_score': p1_avg_score,
            'player2_avg_score': p2_avg_score,
            'average_margin': avg_margin,
            'average_abs_margin': avg_abs_margin,
            'first_player_advantage': first_player_advantage
        }
    
    def print_statistics(self) -> None:
        """Print formatted statistics report."""
        stats = self.get_statistics()
        
        if not stats:
            print("No games to analyze.")
            return
        
        print("\n" + "="*70)
        print(f"STRATEGY ANALYSIS REPORT".center(70))
        print(f"{stats['player1_name']} vs {stats['player2_name']}".center(70))
        print("="*70)
        
        print(f"\n📊 GAME STATISTICS:")
        print(f"   Total Games: {stats['total_games']}")
        
        print(f"\n🏆 WIN RECORD:")
        print(f"   {stats['player1_name']} Wins:  {stats['player1_wins']:>3} ({stats['player1_win_rate']:>6.2f}%)")
        print(f"   {stats['player2_name']} Wins:  {stats['player2_wins']:>3} ({stats['player2_win_rate']:>6.2f}%)")
        print(f"   Draws:                     {stats['draws']:>3} ({stats['draw_rate']:>6.2f}%)")
        
        print(f"\n💰 SCORING ANALYSIS:")
        print(f"   {stats['player1_name']} Total:     {stats['player1_total_score']:>12,}")
        print(f"   {stats['player2_name']} Total:     {stats['player2_total_score']:>12,}")
        print(f"   Difference:              {abs(stats['player1_total_score'] - stats['player2_total_score']):>12,}")
        
        print(f"\n📈 AVERAGE PERFORMANCE:")
        print(f"   {stats['player1_name']} Avg/Game:  {stats['player1_avg_score']:>12.2f}")
        print(f"   {stats['player2_name']} Avg/Game:  {stats['player2_avg_score']:>12.2f}")
        print(f"   Avg Margin (P1 - P2):    {stats['average_margin']:>12.2f}")
        print(f"   Avg Abs Margin:          {stats['average_abs_margin']:>12.2f}")
        
        print(f"\n⚡ FIRST-PLAYER ADVANTAGE ANALYSIS:")
        if stats['first_player_advantage'] > 0:
            print(f"   First Player has {abs(stats['first_player_advantage']):.2f}% more wins")
        elif stats['first_player_advantage'] < 0:
            print(f"   Second Player has {abs(stats['first_player_advantage']):.2f}% more wins")
        else:
            print(f"   No first-player advantage observed")
        
        print("\n" + "="*70 + "\n")
    
    def get_winner_analysis(self) -> Tuple[str, float]:
        """
        Determine which strategy is better based on win rate.
        
        Returns:
            Tuple of (winner_name, advantage_percentage)
        """
        stats = self.get_statistics()
        
        if not stats:
            return "Unknown", 0.0
        
        if stats['player1_wins'] > stats['player2_wins']:
            return stats['player1_name'], \
                   ((stats['player1_wins'] - stats['player2_wins']) / stats['total_games']) * 100
        elif stats['player2_wins'] > stats['player1_wins']:
            return stats['player2_name'], \
                   ((stats['player2_wins'] - stats['player1_wins']) / stats['total_games']) * 100
        else:
            return "TIE", 0.0
    
    def get_score_advantage(self) -> Tuple[str, float]:
        """
        Determine which strategy scores more points on average.
        
        Returns:
            Tuple of (better_strategy_name, avg_score_difference)
        """
        stats = self.get_statistics()
        
        if not stats:
            return "Unknown", 0.0
        
        score_diff = stats['player1_avg_score'] - stats['player2_avg_score']
        
        if score_diff > 0:
            return stats['player1_name'], score_diff
        elif score_diff < 0:
            return stats['player2_name'], abs(score_diff)
        else:
            return "TIE", 0.0
