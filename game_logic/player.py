"""
Player - Abstract player class and strategy implementations
"""

from abc import ABC, abstractmethod
from typing import List


class Player(ABC):
    """
    Abstract base class for game players.
    
    All players implement a strategy for deciding which end to select from.
    Subclasses must implement the decide() method.
    """
    
    def __init__(self, name: str):
        """
        Initialize a player.
        
        Args:
            name: The player's name/identifier
        """
        self.name = name
        self.score = 0
        self.moves = []
    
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
        """Reset the player's score and move history for a new game."""
        self.score = 0
        self.moves = []
    
    def add_score(self, prize: int, side: str = None):
        """
        Add a prize to the player's score.
        
        Args:
            prize: Prize value to add
            side: 'left' or 'right' - the side selected (for history)
        """
        self.score += prize
        self.moves.append({'prize': prize, 'side': side})
    
    def get_total_moves(self) -> int:
        """Get the number of moves this player made."""
        return len(self.moves)


class GreedyPlayer(Player):
    """
    Greedy strategy: Always select the maximum prize between left and right ends.
    
    This is the optimal strategy for the two-ended selection problem.
    Proven to maximize score regardless of opponent strategy.
    """
    
    def decide(self, available_prizes: List[int]) -> str:
        """
        Select the end with the higher prize value.
        
        Args:
            available_prizes: Current available prizes
            
        Returns:
            'left' or 'right' based on which has higher value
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
    
    Weighs immediate prize value (80%) vs future best options (20%).
    This tries to balance taking high-value prizes with good positioning.
    """
    
    def decide(self, available_prizes: List[int]) -> str:
        """
        Select using weighted scoring of immediate and future value.
        
        Args:
            available_prizes: Current available prizes
            
        Returns:
            'left' or 'right'
        """
        if not available_prizes:
            raise ValueError("No prizes available")
        
        if len(available_prizes) == 1:
            return 'left'
        
        left_prize = available_prizes[0]
        right_prize = available_prizes[-1]
        
        # Weight: 80% immediate value + 20% future advantage
        if len(available_prizes) > 2:
            # Future best after taking left
            left_future_best = max(available_prizes[1], available_prizes[-1])
            # Future best after taking right
            right_future_best = max(available_prizes[0], available_prizes[-2])
            
            left_score = left_prize * 0.8 + left_future_best * 0.2
            right_score = right_prize * 0.8 + right_future_best * 0.2
        else:
            left_score = left_prize * 0.9 + available_prizes[-1] * 0.1
            right_score = right_prize * 0.9 + available_prizes[0] * 0.1
        
        return 'left' if left_score >= right_score else 'right'


class AdaptivePlayer(Player):
    """
    Adaptive strategy: Adjust strategy based on game progress phase.
    
    - Early game (< 30%): Prioritize maximum value
    - Mid game (30-70%): Balance immediate and future value  
    - Late game (> 70%): Heavy focus on immediate value
    """
    
    def decide(self, available_prizes: List[int]) -> str:
        """
        Adaptively decide based on remaining game state.
        
        Args:
            available_prizes: Current available prizes
            
        Returns:
            'left' or 'right'
        """
        if not available_prizes:
            raise ValueError("No prizes available")
        
        if len(available_prizes) == 1:
            return 'left'
        
        left_prize = available_prizes[0]
        right_prize = available_prizes[-1]
        remaining_count = len(available_prizes)
        total_count = len(self.moves) + remaining_count
        
        # Calculate game progress
        game_progress = len(self.moves) / total_count if total_count > 0 else 0
        
        # Early game: maximize immediate value
        if game_progress < 0.3:
            return 'left' if left_prize >= right_prize else 'right'
        
        # Late game: heavy immediate value weight
        elif game_progress > 0.7:
            if len(available_prizes) > 2:
                left_future = max(available_prizes[1], available_prizes[-1])
                right_future = max(available_prizes[0], available_prizes[-2])
                left_score = left_prize * 0.95 + left_future * 0.05
                right_score = right_prize * 0.95 + right_future * 0.05
            else:
                left_score = left_prize
                right_score = right_prize
            return 'left' if left_score >= right_score else 'right'
        
        # Mid game: balance both factors
        else:
            if len(available_prizes) > 2:
                left_future = max(available_prizes[1], available_prizes[-1])
                right_future = max(available_prizes[0], available_prizes[-2])
                left_score = left_prize * 0.7 + left_future * 0.3
                right_score = right_prize * 0.7 + right_future * 0.3
            else:
                left_score = left_prize * 0.7 + available_prizes[-1] * 0.3
                right_score = right_prize * 0.7 + available_prizes[0] * 0.3
            return 'left' if left_score >= right_score else 'right'


class HumanPlayer(Player):
    """
    Human player - Interactive strategy via user input.
    
    Allows a real person to play the game by choosing left or right each turn.
    """
    
    def decide(self, available_prizes: List[int]) -> str:
        """
        Ask the human player to choose left or right.
        
        Args:
            available_prizes: Current available prizes
            
        Returns:
            'left' or 'right'
        """
        if not available_prizes:
            raise ValueError("No prizes available")
        
        left_prize = available_prizes[0]
        right_prize = available_prizes[-1]
        
        print(f"\n{self.name}'s Turn!")
        print(f"  Left end:  {left_prize}")
        print(f"  Right end: {right_prize}")
        print(f"  Remaining prizes: {len(available_prizes)}")
        
        while True:
            choice = input("Choose 'L' for left or 'R' for right: ").strip().upper()
            # Remove any quotes or special characters user might have entered
            choice = choice.strip("'\"").strip()
            
            if choice in ['L', 'LEFT']:
                return 'left'
            elif choice in ['R', 'RIGHT']:
                return 'right'
            else:
                print("Invalid choice. Please enter L or R (without quotes).")
