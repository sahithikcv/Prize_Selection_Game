"""
Game Result - Data class for storing game results
"""

from dataclasses import dataclass


@dataclass
class GameResult:
    """
    Data class to store results of a single game.
    
    Attributes:
        player1_score (int): Final score of player 1
        player2_score (int): Final score of player 2
        player1_name (str): Name of player 1
        player2_name (str): Name of player 2
        winner (str): Name of the winning player
        margin (int): Score difference (positive if player 1 wins)
        total_moves (int): Total number of moves made in the game
    """
    player1_score: int
    player2_score: int
    player1_name: str
    player2_name: str
    winner: str
    margin: int
    total_moves: int
