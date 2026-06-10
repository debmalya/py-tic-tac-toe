"""AI Player module for Tic-Tac-Toe using Minimax algorithm."""

import random
from typing import Tuple, Optional
from player import Player
from board import Board


class AIPlayer(Player):
    """AI player using Minimax algorithm."""
    
    def __init__(self, symbol: str, difficulty: str = 'hard') -> None:
        """
        Initialize AI player.
        
        Args:
            symbol: 'X' or 'O'
            difficulty: 'easy' (random), 'medium' (random + block), or 'hard' (minimax)
        """
        super().__init__(symbol)
        self.difficulty = difficulty
        self.opponent_symbol = 'O' if symbol == 'X' else 'X'
    
    def get_move(self, board: Board) -> Tuple[int, int]:
        """
        Get AI's move based on difficulty level.
        
        Args:
            board: Current game board
            
        Returns:
            Tuple of (row, column) for the move
        """
        if self.difficulty == 'easy':
            return self._get_random_move(board)
        elif self.difficulty == 'medium':
            return self._get_medium_move(board)
        else:  # hard
            return self._get_best_move(board)
    
    def _get_random_move(self, board: Board) -> Tuple[int, int]:
        """Return a random empty cell."""
        empty_cells = board.get_empty_cells()
        return random.choice(empty_cells) if empty_cells else (-1, -1)
    
    def _get_medium_move(self, board: Board) -> Tuple[int, int]:
        """
        Medium difficulty: prefer winning or blocking moves, otherwise random.
        """
        # Check if AI can win
        for row, col in board.get_empty_cells():
            if self._would_win(board, row, col, self.symbol):
                return (row, col)
        
        # Block opponent's winning move
        for row, col in board.get_empty_cells():
            if self._would_win(board, row, col, self.opponent_symbol):
                return (row, col)
        
        # Otherwise random move
        return self._get_random_move(board)
    
    def _get_best_move(self, board: Board) -> Tuple[int, int]:
        """
        Hard difficulty: use Minimax algorithm to find best move.
        """
        _, best_move = self._minimax(board, self.symbol)
        return best_move if best_move else self._get_random_move(board)
    
    def _minimax(self, board: Board, current_player: str) -> Tuple[int, Tuple[int, int]]:
        """
        Minimax algorithm implementation.
        
        Returns:
            Tuple of (score, best_move)
        """
        winner = board.get_winner()
        
        # Base cases
        if winner == self.symbol:
            return (10, (-1, -1))
        elif winner == self.opponent_symbol:
            return (-10, (-1, -1))
        elif board.is_draw():
            return (0, (-1, -1))
        
        # Recursive case
        best_move = None
        if current_player == self.symbol:
            best_score = float('-inf')
            for row, col in board.get_empty_cells():
                board.set_cell(row, col, current_player)
                score, _ = self._minimax(board, self.opponent_symbol)
                board.set_cell(row, col, None)  # Undo move
                
                if score > best_score:
                    best_score = score
                    best_move = (row, col)
            return (best_score, best_move)
        else:
            best_score = float('inf')
            for row, col in board.get_empty_cells():
                board.set_cell(row, col, current_player)
                score, _ = self._minimax(board, self.symbol)
                board.set_cell(row, col, None)  # Undo move
                
                if score < best_score:
                    best_score = score
                    best_move = (row, col)
            return (best_score, best_move)
    
    def _would_win(self, board: Board, row: int, col: int, symbol: str) -> bool:
        """Check if placing symbol at (row, col) would result in a win."""
        board.set_cell(row, col, symbol)
        winner = board.get_winner()
        board.set_cell(row, col, None)
        return winner == symbol