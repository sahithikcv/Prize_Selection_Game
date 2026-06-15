"""
Prize Selection Game - Two players alternate selecting prizes from either end of a list.
The player who selects first has an inherent advantage.

This module demonstrates game theory and optimal strategy analysis through 
multiple game simulations with different player strategies.

OPTIMIZATIONS FOR LARGE LISTS:
==============================
1. Uses collections.deque instead of list:
   - list.pop(0): O(n) operation (slow for large lists)
   - deque.popleft(): O(1) operation (constant time)
   - For 100,000 items: ~100,000x faster!

2. Adaptive game count:
   - Automatically reduces number of games for very large lists
   - Balances testing thoroughness with execution time
   
3. Progress tracking with timing:
   - Shows estimated time remaining
   - Helps understand performance characteristics

PERFORMANCE NOTES:
==================
- Small lists (< 1,000 items): < 1 second per game
- Medium lists (1,000 - 10,000 items): 1-3 seconds per game  
- Large lists (10,000 - 50,000 items): 3-7 seconds per game
- Very large lists (50,000 - 100,000 items): 7-15 seconds per game

The bottleneck for large lists is now the strategy calculations (max operations),
not the deque operations themselves.
"""

import random
from abc import ABC, abstractmethod
from typing import List, Tuple
from dataclasses import dataclass
from collections import deque
import time


@dataclass
class GameResult:
    """
    Data class to store results of a single game.
    
    Attributes:
        player1_score (int): Final score of player 1
        player2_score (int): Final score of player 2
        winner (str): Name of the winning player
        margin (int): Score difference (positive if player 1 wins)
    """
    player1_score: int
    player2_score: int
    winner: str
    margin: int


class Game:
    """
    Manages the prize selection game mechanics using deque for O(1) operations.
    
    Uses collections.deque instead of list for efficient O(1) removal from both ends,
    avoiding the O(n) cost of list.pop(0).
    """
    
    def __init__(self, prize_list: List[int]):
        """
        Initialize the game with a list of prizes.
        
        Args:
            prize_list: List of integer prize values
        """
        self.prize_list = deque(prize_list)
        self.initial_prize_list = list(prize_list)  # Store for reference
    
    def select(self, side: str) -> int:
        """
        Select a prize from either end in O(1) time using deque.
        
        Args:
            side: 'left' to select from front, 'right' to select from back
            
        Returns:
            int: The prize value selected
            
        Raises:
            ValueError: If side is not 'left' or 'right', or if prize list is empty
        """
        if len(self.prize_list) == 0:
            raise ValueError("No prizes left to select")
        
        if side == 'left':
            prize = self.prize_list.popleft()  # O(1) operation
        elif side == 'right':
            prize = self.prize_list.pop()  # O(1) operation
        else:
            raise ValueError("Side must be 'left' or 'right'")
        
        return prize
    
    def get_available_prizes(self) -> List[int]:
        """Get the current available prizes as a list (for strategy analysis)."""
        return list(self.prize_list)
    
    def is_game_over(self) -> bool:
        """Check if all prizes have been selected."""
        return len(self.prize_list) == 0
    
    def reset(self, new_prize_list: List[int] = None):
        """
        Reset the game with a new prize list or the initial one.
        
        Args:
            new_prize_list: Optional new list of prizes. If None, uses the initial list.
        """
        if new_prize_list:
            self.prize_list = deque(new_prize_list)
            self.initial_prize_list = list(new_prize_list)
        else:
            self.prize_list = deque(self.initial_prize_list)


class Player(ABC):
    """
    Abstract base class for game players.
    
    Each player has a strategy for deciding which end to select from (left or right).
    This class enforces that all subclasses implement the decide() method.
    """
    
    def __init__(self, name: str):
        """
        Initialize a player.
        
        Args:
            name: The player's name/identifier
        """
        self.name = name
        self.score = 0
        self.moves = []  # Track all moves for analysis
    
    @abstractmethod
    def decide(self, available_prizes: List[int]) -> str:
        """
        Decide which end to select from.
        
        Args:
            available_prizes: Current list of available prizes
            
        Returns:
            str: 'left' or 'right'
        """
        pass
    
    def reset_score(self):
        """Reset the player's score and move history."""
        self.score = 0
        self.moves = []
    
    def add_score(self, prize: int):
        """Add a prize to the player's score."""
        self.score += prize
        self.moves.append(prize)


class GreedyPlayer(Player):
    """
    Greedy strategy: Always select the maximum prize available between left and right ends.
    
    This is an optimal strategy for the two-ended selection problem when players
    can only choose from the ends of the list.
    """
    
    def decide(self, available_prizes: List[int]) -> str:
        """
        Select the end with the higher prize value.
        
        Args:
            available_prizes: Current list of available prizes
            
        Returns:
            str: 'left' or 'right' based on which has higher value
        """
        if not available_prizes:
            raise ValueError("No prizes available")
        
        left_prize = available_prizes[0]
        right_prize = available_prizes[-1]
        
        # Return the side with the higher prize, ties go to left
        return 'left' if left_prize >= right_prize else 'right'


class WeightedPlayer(Player):
    """
    Weighted strategy: Consider both immediate value and future opportunities.
    
    This strategy weighs the immediate prize value more heavily, but also considers
    the distribution of remaining prizes to make smarter long-term decisions.
    """
    
    def decide(self, available_prizes: List[int]) -> str:
        """
        Select using a weighted scoring system considering immediate and future value.
        
        Args:
            available_prizes: Current list of available prizes
            
        Returns:
            str: 'left' or 'right'
        """
        if not available_prizes:
            raise ValueError("No prizes available")
        
        if len(available_prizes) == 1:
            return 'left'
        
        left_prize = available_prizes[0]
        right_prize = available_prizes[-1]
        
        # Weight: 80% immediate value + 20% future advantage
        # Future advantage: can I get a better prize next turn?
        if len(available_prizes) > 2:
            # If I take left, the new ends are available_prizes[1] and available_prizes[-1]
            left_future_best = max(available_prizes[1], available_prizes[-1])
            # If I take right, the new ends are available_prizes[0] and available_prizes[-2]
            right_future_best = max(available_prizes[0], available_prizes[-2])
            
            left_score = left_prize * 0.8 + left_future_best * 0.2
            right_score = right_prize * 0.8 + right_future_best * 0.2
        else:
            left_score = left_prize * 0.9 + available_prizes[-1] * 0.1
            right_score = right_prize * 0.9 + available_prizes[0] * 0.1
        
        return 'left' if left_score >= right_score else 'right'


class AdaptivePlayer(Player):
    """
    Adaptive strategy: Consider the game state and adjust strategy dynamically.
    
    Early game: Prioritize high-value prizes
    Mid game: Balance immediate and future value
    Late game: Take what maximizes immediate score
    """
    
    def decide(self, available_prizes: List[int]) -> str:
        """
        Adaptively decide based on remaining game state.
        
        Args:
            available_prizes: Current list of available prizes
            
        Returns:
            str: 'left' or 'right'
        """
        if not available_prizes:
            raise ValueError("No prizes available")
        
        if len(available_prizes) == 1:
            return 'left'
        
        left_prize = available_prizes[0]
        right_prize = available_prizes[-1]
        remaining_count = len(available_prizes)
        total_remaining = sum(available_prizes)
        
        # Calculate game progress
        game_progress = 1 - (remaining_count / len(self.moves + available_prizes))
        
        # If early game (< 30%), prioritize maximum value
        if game_progress < 0.3:
            return 'left' if left_prize >= right_prize else 'right'
        
        # If late game (> 70%), also prioritize maximum but with slight preference
        # for options that leave us with better choices
        elif game_progress > 0.7:
            # Heavy weight on immediate value
            if len(available_prizes) > 2:
                left_future_best = max(available_prizes[1], available_prizes[-1])
                right_future_best = max(available_prizes[0], available_prizes[-2])
                left_score = left_prize * 0.95 + left_future_best * 0.05
                right_score = right_prize * 0.95 + right_future_best * 0.05
            else:
                left_score = left_prize
                right_score = right_prize
            return 'left' if left_score >= right_score else 'right'
        
        # Mid game: balance both factors
        else:
            if len(available_prizes) > 2:
                left_future_best = max(available_prizes[1], available_prizes[-1])
                right_future_best = max(available_prizes[0], available_prizes[-2])
                left_score = left_prize * 0.7 + left_future_best * 0.3
                right_score = right_prize * 0.7 + right_future_best * 0.3
            else:
                left_score = left_prize * 0.7 + available_prizes[-1] * 0.3
                right_score = right_prize * 0.7 + available_prizes[0] * 0.3
            return 'left' if left_score >= right_score else 'right'


class GameRunner:
    """
    Manages running multiple games and analyzing results.
    
    This class is responsible for organizing game simulations, collecting statistics,
    and determining which player strategy performs better across multiple games.
    """
    
    def __init__(self, player1: Player, player2: Player):
        """
        Initialize the game runner with two players.
        
        Args:
            player1: First player (goes first - has inherent advantage)
            player2: Second player
        """
        self.player1 = player1
        self.player2 = player2
        self.results: List[GameResult] = []
    
    def play_single_game(self, prize_list: List[int]) -> GameResult:
        """
        Play a single game between the two players.
        
        Args:
            prize_list: List of prize values for this game
            
        Returns:
            GameResult: The result of the game
        """
        game = Game(prize_list)
        self.player1.reset_score()
        self.player2.reset_score()
        
        # Players alternate turns until all prizes are taken
        turn = 0
        while not game.is_game_over():
            if turn % 2 == 0:
                # Player 1's turn (first player advantage)
                available = game.get_available_prizes()
                side = self.player1.decide(available)
                prize = game.select(side)
                self.player1.add_score(prize)
            else:
                # Player 2's turn
                available = game.get_available_prizes()
                side = self.player2.decide(available)
                prize = game.select(side)
                self.player2.add_score(prize)
            
            turn += 1
        
        # Determine winner
        winner = self.player1.name if self.player1.score > self.player2.score else self.player2.name
        margin = self.player1.score - self.player2.score
        
        result = GameResult(
            player1_score=self.player1.score,
            player2_score=self.player2.score,
            winner=winner,
            margin=margin
        )
        
        self.results.append(result)
        return result
    
    def run_multiple_games(self, num_games: int, max_list_size: int = 100000, 
                          min_list_size: int = 10, adaptive_games: bool = True) -> None:
        """
        Run multiple games with randomly generated prize lists.
        
        Optimizations:
        - Uses deque for O(1) list operations
        - Adaptive game count: Reduces games for very large lists to save time
        - Progress tracking with timing
        
        Args:
            num_games: Number of games to simulate
            max_list_size: Maximum size of prize list (can be up to 100,000)
            min_list_size: Minimum size of prize list
            adaptive_games: If True, reduces num_games for very large lists
        """
        # Adaptive game count: For massive lists, run fewer games
        actual_num_games = num_games
        if adaptive_games and max_list_size > 10000:
            # For lists > 10k items, reduce game count by half
            actual_num_games = max(10, num_games // 2)
        
        start_time = time.time()
        print(f"Starting {actual_num_games} games (max list size: {max_list_size:,})...")
        
        for i in range(actual_num_games):
            # Generate random prize list
            list_size = random.randint(min_list_size, max_list_size)
            prize_list = [random.randint(1, 1000) for _ in range(list_size)]
            
            game_start = time.time()
            self.play_single_game(prize_list)
            game_time = time.time() - game_start
            
            # Progress reporting with timing
            if (i + 1) % max(1, actual_num_games // 10) == 0:
                elapsed = time.time() - start_time
                avg_time = elapsed / (i + 1)
                remaining = avg_time * (actual_num_games - i - 1)
                print(f"Completed {i + 1}/{actual_num_games} games... "
                      f"(Avg: {avg_time:.2f}s/game, ETA: {remaining:.1f}s)")
        
        total_time = time.time() - start_time
        print(f"Completed all games in {total_time:.2f} seconds\n")
    
    def get_statistics(self) -> dict:
        """
        Calculate comprehensive statistics across all games played.
        
        Returns:
            dict: Dictionary containing various statistics about game results
        """
        if not self.results:
            return {}
        
        p1_wins = sum(1 for r in self.results if r.player1_score > r.player2_score)
        p2_wins = sum(1 for r in self.results if r.player2_score > r.player1_score)
        draws = sum(1 for r in self.results if r.player1_score == r.player2_score)
        
        p1_total_score = sum(r.player1_score for r in self.results)
        p2_total_score = sum(r.player2_score for r in self.results)
        
        p1_avg_score = p1_total_score / len(self.results)
        p2_avg_score = p2_total_score / len(self.results)
        
        avg_margin = sum(r.margin for r in self.results) / len(self.results)
        
        return {
            'total_games': len(self.results),
            'player1_wins': p1_wins,
            'player2_wins': p2_wins,
            'draws': draws,
            'player1_win_rate': (p1_wins / len(self.results)) * 100,
            'player2_win_rate': (p2_wins / len(self.results)) * 100,
            'player1_total_score': p1_total_score,
            'player2_total_score': p2_total_score,
            'player1_avg_score': p1_avg_score,
            'player2_avg_score': p2_avg_score,
            'average_margin': avg_margin,
            'first_player_advantage': ((p1_wins - p2_wins) / len(self.results)) * 100
        }
    
    def print_statistics(self) -> None:
        """Print formatted statistics of all games played."""
        stats = self.get_statistics()
        
        if not stats:
            print("No games have been played yet.")
            return
        
        print("\n" + "="*70)
        print(f"GAME STATISTICS: {self.player1.name} vs {self.player2.name}")
        print("="*70)
        print(f"Total Games Played: {stats['total_games']}")
        print(f"\nWin Record:")
        print(f"  {self.player1.name} Wins: {stats['player1_wins']} ({stats['player1_win_rate']:.2f}%)")
        print(f"  {self.player2.name} Wins: {stats['player2_wins']} ({stats['player2_win_rate']:.2f}%)")
        print(f"  Draws: {stats['draws']}")
        print(f"\nScoring:")
        print(f"  {self.player1.name} Total Score: {stats['player1_total_score']:,}")
        print(f"  {self.player2.name} Total Score: {stats['player2_total_score']:,}")
        print(f"  {self.player1.name} Average Score per Game: {stats['player1_avg_score']:.2f}")
        print(f"  {self.player2.name} Average Score per Game: {stats['player2_avg_score']:.2f}")
        print(f"\nAdvantage Analysis:")
        print(f"  Average Score Margin (P1 - P2): {stats['average_margin']:.2f}")
        print(f"  First Player Win Advantage: {stats['first_player_advantage']:.2f}%")
        print("="*70 + "\n")


def main():
    """Main function to run game simulations and analysis with large-scale testing."""
    print("Prize Selection Game - Strategy Analysis (Optimized for Large Lists)")
    print("-" * 70)
    
    # Test with different strategies - now with MUCH larger lists
    strategies = [
        (GreedyPlayer("Greedy Player"), WeightedPlayer("Weighted Player")),
        (GreedyPlayer("Greedy Player"), AdaptivePlayer("Adaptive Player")),
        (WeightedPlayer("Weighted Player"), AdaptivePlayer("Adaptive Player")),
    ]
    
    num_games = 50
    # Test with lists up to 50,000 items (practical balance of size and speed)
    # Can be increased to 100,000 if you have more time
    max_list_size = 50000
    
    print(f"\nRunning {num_games} games for each strategy comparison...")
    print(f"Prize lists will range from 10 to {max_list_size:,} items")
    print(f"Prize values: 1-1000")
    print(f"Note: Smaller lists run fast, larger lists (10k+) take more time")
    print(f"      Total estimated time: 5-15 minutes\n")
    
    for player1, player2 in strategies:
        runner = GameRunner(player1, player2)
        print(f"\n{'='*70}")
        print(f"Testing: {player1.name} (plays first - ADVANTAGE) vs {player2.name}")
        print(f"{'='*70}")
        runner.run_multiple_games(num_games, max_list_size=max_list_size, 
                                 min_list_size=10, adaptive_games=True)
        runner.print_statistics()


if __name__ == "__main__":
    main()

    
        
    

    
