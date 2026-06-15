"""
Game - Core game mechanics using efficient deque operations
"""

from collections import deque
from typing import List


class Game:
    """
    Manages the prize selection game mechanics using deque for O(1) operations.
    
    Uses collections.deque instead of list for efficient O(1) removal from both ends,
    avoiding the O(n) cost of list.pop(0).
    
    Game Flow:
    - Players alternate turns
    - Each turn: a player chooses 'left' or 'right' to select a prize from that end
    - Game ends when all prizes are selected
    - Winner: player with highest total score
    """
    
    def __init__(self, prize_list: List[int]):
        """
        Initialize the game with a list of prizes.
        
        Args:
            prize_list: List of integer prize values to compete for
        """
        self.prize_list = deque(prize_list)
        self.initial_prize_list = list(prize_list)
        self.move_count = 0
        self.move_history = []
    
    def select(self, side: str) -> int:
        """
        Select a prize from either end in O(1) time.
        
        Args:
            side: 'left' to select from front, 'right' to select from back
            
        Returns:
            int: The prize value selected
            
        Raises:
            ValueError: If invalid side or no prizes left
        """
        if len(self.prize_list) == 0:
            raise ValueError("No prizes left to select")
        
        if side == 'left':
            prize = self.prize_list.popleft()  # O(1) operation
        elif side == 'right':
            prize = self.prize_list.pop()  # O(1) operation
        else:
            raise ValueError("Side must be 'left' or 'right'")
        
        self.move_count += 1
        self.move_history.append({
            'move': self.move_count,
            'side': side,
            'prize': prize
        })
        
        return prize
    
    def get_available_prizes(self) -> List[int]:
        """
        Get the current available prizes as a list.
        
        Returns:
            List of current available prizes
        """
        return list(self.prize_list)
    
    def get_ends(self) -> tuple:
        """
        Get the prizes at both ends without removing them.
        
        Returns:
            tuple: (left_prize, right_prize) or (None, None) if empty
        """
        if len(self.prize_list) == 0:
            return None, None
        return self.prize_list[0], self.prize_list[-1]
    
    def is_game_over(self) -> bool:
        """Check if all prizes have been selected."""
        return len(self.prize_list) == 0
    
    def get_remaining_count(self) -> int:
        """Get number of prizes remaining."""
        return len(self.prize_list)
    
    def reset(self, new_prize_list: List[int] = None):
        """
        Reset the game with a new prize list or the initial one.
        
        Args:
            new_prize_list: Optional new list of prizes
        """
        if new_prize_list:
            self.prize_list = deque(new_prize_list)
            self.initial_prize_list = list(new_prize_list)
        else:
            self.prize_list = deque(self.initial_prize_list)
        
        self.move_count = 0
        self.move_history = []
    
    def get_move_history(self) -> List[dict]:
        """Get the history of all moves made."""
        return self.move_history.copy()
