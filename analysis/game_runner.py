"""
Game Runner - Automated testing of multiple games with statistics
"""

import random
import time
from typing import List
from game_logic import Game, Player, GameResult


class GameRunner:
    """
    Manages running multiple games automatically and collecting results.
    
    Used for strategy analysis: testing which strategy performs better
    across many games with varying prize distributions.
    """
    
    def __init__(self, player1: Player, player2: Player):
        """
        Initialize the game runner with two players.
        
        Args:
            player1: First player (plays first - has inherent advantage)
            player2: Second player
        """
        self.player1 = player1
        self.player2 = player2
        self.results: List[GameResult] = []
    
    def play_single_game(self, prize_list: List[int]) -> GameResult:
        """
        Play a single game between the two players (no UI feedback).
        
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
                self.player1.add_score(prize, side)
            else:
                # Player 2's turn
                available = game.get_available_prizes()
                side = self.player2.decide(available)
                prize = game.select(side)
                self.player2.add_score(prize, side)
            
            turn += 1
        
        # Determine winner
        winner = self.player1.name if self.player1.score > self.player2.score else self.player2.name
        margin = self.player1.score - self.player2.score
        
        result = GameResult(
            player1_score=self.player1.score,
            player2_score=self.player2.score,
            player1_name=self.player1.name,
            player2_name=self.player2.name,
            winner=winner,
            margin=margin,
            total_moves=game.move_count
        )
        
        self.results.append(result)
        return result
    
    def run_multiple_games(self, num_games: int, max_list_size: int = 100000, 
                          min_list_size: int = 10, adaptive_games: bool = True) -> None:
        """
        Run multiple games with randomly generated prize lists.
        
        Args:
            num_games: Number of games to simulate
            max_list_size: Maximum size of prize list (up to 100,000)
            min_list_size: Minimum size of prize list
            adaptive_games: If True, reduces num_games for very large lists
        """
        # Adaptive game count: For massive lists, run fewer games
        actual_num_games = num_games
        if adaptive_games and max_list_size > 10000:
            actual_num_games = max(10, num_games // 2)
        
        start_time = time.time()
        print(f"Starting {actual_num_games} games (max list size: {max_list_size:,})...")
        
        for i in range(actual_num_games):
            # Generate random prize list
            list_size = random.randint(min_list_size, max_list_size)
            prize_list = [random.randint(1, 1000) for _ in range(list_size)]
            
            self.play_single_game(prize_list)
            
            # Progress reporting
            if (i + 1) % max(1, actual_num_games // 10) == 0:
                elapsed = time.time() - start_time
                avg_time = elapsed / (i + 1)
                remaining = avg_time * (actual_num_games - i - 1)
                print(f"Completed {i + 1}/{actual_num_games} games... "
                      f"(Avg: {avg_time:.2f}s/game, ETA: {remaining:.1f}s)")
        
        total_time = time.time() - start_time
        print(f"Completed all games in {total_time:.2f} seconds\n")
    
    def get_results(self) -> List[GameResult]:
        """Get all game results."""
        return self.results.copy()
    
    def reset_results(self):
        """Clear all stored results."""
        self.results = []
