"""Player module for Tic-Tac-Toe game."""

from abc import ABC, abstractmethod
from typing import Tuple
from board import Board


class Player(ABC):
    """Abstract base class for players."""
    
    def __init__(self, symbol: str) -> None:
        """
        Initialize a player.
        
        Args:
            symbol: 'X' or 'O'
        """
        if symbol not in ('X', 'O'):
            raise ValueError("Symbol must be 'X' or 'O'")
        self.symbol = symbol
    
    @abstractmethod
    def get_move(self, board: Board) -> Tuple[int, int]:
        """
        Get the player's next move.
        
        Args:
            board: Current game board
            
        Returns:
            Tuple of (row, column) for the move
        """
        pass
    
    def __str__(self) -> str:
        return f"Player {self.symbol}"


class HumanPlayer(Player):
    """Human player that gets input from console."""
    
    def get_move(self, board: Board) -> Tuple[int, int]:
        """
        Get move from user input.
        
        Args:
            board: Current game board
            
        Returns:
            Tuple of (row, column) for the move
        """
        while True:
            try:
                move_input = input(f"{self.symbol}'s turn. Enter row and column (0-2, space separated): ")
                row_str, col_str = move_input.split()
                row, col = int(row_str), int(col_str)
                
                if not (0 <= row < 3 and 0 <= col < 3):
                    print("Coordinates must be between 0 and 2. Try again.")
                    continue
                
                if board.is_empty(row, col):
                    return row, col
                else:
                    print("That cell is already occupied. Try again.")
            except (ValueError, IndexError):
                print("Invalid input. Please enter two numbers between 0-2 separated by space.")