"""Game module for Tic-Tac-Toe game logic."""

from typing import Optional
from board import Board
from player import Player


class TicTacToeGame:
    """Manages the Tic-Tac-Toe game flow."""
    
    def __init__(self, player1: Player, player2: Player) -> None:
        """
        Initialize the game with two players.
        
        Args:
            player1: First player (usually 'X')
            player2: Second player (usually 'O')
        """
        self.board = Board()
        self.players = [player1, player2]
        self.current_player_index = 0
        self.winner: Optional[str] = None
        self.is_game_over = False
    
    @property
    def current_player(self) -> Player:
        """Get the current player."""
        return self.players[self.current_player_index]
    
    def make_move(self, row: int, col: int) -> bool:
        """
        Make a move for the current player.
        
        Args:
            row: Row index (0-2)
            col: Column index (0-2)
            
        Returns:
            True if move was valid and game continues, False if invalid
            
        Raises:
            ValueError: If game is already over
        """
        if self.is_game_over:
            raise ValueError("Game is already over. Start a new game to continue playing.")
        
        try:
            self.board.set_cell(row, col, self.current_player.symbol)
        except ValueError as e:
            print(f"Invalid move: {e}")
            return False
        
        # Check for win or draw
        self.winner = self.board.get_winner()
        if self.winner:
            self.is_game_over = True
            return True
        elif self.board.is_draw():
            self.is_game_over = True
            return True
        
        # Switch to next player
        self.current_player_index = (self.current_player_index + 1) % 2
        return True
    
    def get_game_state(self) -> dict:
        """
        Get current game state.
        
        Returns:
            Dictionary with game state information
        """
        return {
            'board': str(self.board),
            'board_grid': [[self.board.get_cell(r, c) for c in range(3)] for r in range(3)],
            'current_player': self.current_player.symbol,
            'winner': self.winner,
            'is_game_over': self.is_game_over,
            'is_draw': self.board.is_draw() if self.is_game_over else False
        }
    
    def reset(self) -> None:
        """Reset the game for a new round."""
        self.board.clear()
        self.current_player_index = 0
        self.winner = None
        self.is_game_over = False
    
    def play_turn(self, row: int, col: int) -> bool:
        """
        Play a single turn with given move.
        
        Args:
            row: Row index (0-2)
            col: Column index (0-2)
            
        Returns:
            True if move was valid and processed
        """
        return self.make_move(row, col)