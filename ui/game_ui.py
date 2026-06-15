"""
Game UI - Interactive frontend for playing the prize selection game
"""

import random
from typing import Tuple
from game_logic import Game, Player, GameResult


class GameUI:
    """
    Interactive user interface for the prize selection game.
    
    Handles all display and interaction with the player during gameplay.
    Provides move-by-move feedback and game state visualization.
    """
    
    def __init__(self, player1: Player, player2: Player, prize_list: list = None):
        """
        Initialize the game UI with two players.
        
        Args:
            player1: First player (plays first - has advantage)
            player2: Second player
            prize_list: Optional predefined list of prizes. If None, user will be prompted.
        """
        self.player1 = player1
        self.player2 = player2
        self.prize_list = prize_list
        self.game = None
    
    def welcome(self):
        """Display welcome message and game rules."""
        print("\n" + "="*70)
        print("PRIZE SELECTION GAME".center(70))
        print("="*70)
        print("\n📋 GAME RULES:")
        print("   • Two players take turns selecting prizes")
        print("   • Each turn: choose LEFT or RIGHT end of the remaining prizes")
        print("   • Prizes are removed from the pool after selection")
        print("   • Game ends when all prizes are claimed")
        print("   • Winner: player with the highest total score")
        print(f"\n👥 PLAYERS:")
        print(f"   • Player 1 (plays first): {self.player1.name}")
        print(f"   • Player 2: {self.player2.name}")
        print("\n" + "="*70 + "\n")
    
    def setup_prizes(self) -> list:
        """
        Set up the prize list by generating random prizes with selectable size.
        
        Returns:
            List of prize values to use in the game
        """
        if self.prize_list:
            return self.prize_list
        
        print("\n🎁 PRIZE SETUP:")
        print("Generate random prizes or enter custom list")
        print("\nOptions:")
        print("  1. Random generation (recommended)")
        print("  2. Enter custom prizes manually")
        
        choice = input("\nChoose option (1-2): ").strip()
        
        if choice == '1':
            # Random generation
            while True:
                try:
                    size = int(input("\nHow many random prizes? (5-100): ").strip())
                    if 5 <= size <= 100:
                        break
                    else:
                        print("❌ Please enter a number between 5 and 100.")
                except ValueError:
                    print("❌ Please enter a valid number.")
            
            # Generate random prizes between 10 and 500
            prizes = [random.randint(10, 500) for _ in range(size)]
            
            print(f"\n✅ Generated {len(prizes)} random prizes")
            print(f"   Range: 10-500")
            print(f"   Total value: {sum(prizes)}")
        else:
            # Manual entry
            print("\nEnter prize values separated by commas")
            print("Example: 10,50,100,25,200")
            print("Or press Enter to use default: 10,15,150,100,200,1")
            
            user_input = input("\nPrize list: ").strip()
            
            if not user_input:
                prizes = [10, 15, 150, 100, 200, 1]
            else:
                try:
                    prizes = [int(x.strip()) for x in user_input.split(',')]
                    if not prizes:
                        raise ValueError("Empty list")
                except ValueError:
                    print("❌ Invalid input. Using default prizes.")
                    prizes = [10, 15, 150, 100, 200, 1]
        
        return prizes
    
    def display_game_state(self, turn_num: int, current_player: Player):
        """
        Display the current game state before a move.
        
        Args:
            turn_num: Current turn number
            current_player: Player whose turn it is
        """
        available = self.game.get_available_prizes()
        left, right = self.game.get_ends()
        
        print(f"\n{'─'*80}")
        print(f"TURN {turn_num} - {current_player.name}'s Turn")
        print(f"{'─'*80}")
        
        # Display score
        print(f"\n📊 CURRENT SCORES:")
        print(f"   {self.player1.name}: {self.player1.score}")
        print(f"   {self.player2.name}: {self.player2.score}")
        
        # Display available prizes
        print(f"\n💰 REMAINING PRIZES ({len(available)} left):")
        if len(available) > 0:
            # Format the list nicely
            if len(available) <= 15:
                # Show all if 15 or fewer
                formatted = " ".join(str(p).rjust(5) for p in available)
                print(f"   {formatted}")
            else:
                # Show first 5, middle indicator, last 5
                first_5 = " ".join(str(p).rjust(5) for p in available[:5])
                last_5 = " ".join(str(p).rjust(5) for p in available[-5:])
                middle_count = len(available) - 10
                print(f"   {first_5}  [{middle_count} more]  {last_5}")
            print(f"   Choices: LEFT: {left} | RIGHT: {right}")
        
        print()
    
    def display_move(self, player: Player, side: str, prize: int):
        """
        Display feedback for a move made.
        
        Args:
            player: Player who made the move
            side: 'left' or 'right'
            prize: Prize value selected
        """
        emoji = "◀️" if side == 'left' else "▶️"
        print(f"   {emoji} {player.name} chose {side.upper()}: +{prize} points")
    
    def play_game(self) -> GameResult:
        """
        Run an interactive game session.
        
        Returns:
            GameResult: The result of the game
        """
        self.welcome()
        
        # Setup prizes
        prizes = self.setup_prizes()
        self.game = Game(prizes)
        
        # Reset players
        self.player1.reset_score()
        self.player2.reset_score()
        
        turn = 0
        
        # Game loop
        while not self.game.is_game_over():
            turn += 1
            
            # Determine current player
            current_player = self.player1 if turn % 2 == 1 else self.player2
            other_player = self.player2 if turn % 2 == 1 else self.player1
            
            # Display game state
            self.display_game_state(turn, current_player)
            
            # Get player's choice
            available = self.game.get_available_prizes()
            side = current_player.decide(available)
            
            # Execute move
            prize = self.game.select(side)
            current_player.score += prize
            
            # Display the move
            self.display_move(current_player, side, prize)
        
        # Game over
        self.display_results()
        
        # Determine winner
        if self.player1.score > self.player2.score:
            winner = self.player1.name
        elif self.player2.score > self.player1.score:
            winner = self.player2.name
        else:
            winner = "Tie"
        
        margin = abs(self.player1.score - self.player2.score)
        
        return GameResult(
            player1_score=self.player1.score,
            player2_score=self.player2.score,
            player1_name=self.player1.name,
            player2_name=self.player2.name,
            winner=winner,
            margin=margin,
            total_moves=turn
        )
    
    def display_results(self):
        """Display final game results."""
        print(f"\n{'═'*80}")
        print("GAME OVER!".center(80))
        print(f"{'═'*80}\n")
        
        print("🏆 FINAL SCORES:")
        print(f"   {self.player1.name}: {self.player1.score}")
        print(f"   {self.player2.name}: {self.player2.score}")
        
        if self.player1.score > self.player2.score:
            print(f"\n🥇 {self.player1.name} WINS! (+{self.player1.score - self.player2.score} margin)")
        elif self.player2.score > self.player1.score:
            print(f"\n🥇 {self.player2.name} WINS! (+{self.player2.score - self.player1.score} margin)")
        else:
            print("\n🤝 It's a TIE!")
        
        print()
