"""Unit tests for AIPlayer class."""

import unittest
from unittest.mock import patch
from src.board import Board
from src.ai_player import AIPlayer


class TestAIPlayer(unittest.TestCase):
    """Test cases for AI Player."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.ai_x = AIPlayer('X', 'hard')
        self.ai_o = AIPlayer('O', 'hard')
        self.board = Board()
    
    def test_ai_initialization(self):
        """Test AI player initialization."""
        self.assertEqual(self.ai_x.symbol, 'X')
        self.assertEqual(self.ai_o.symbol, 'O')
        self.assertEqual(self.ai_x.opponent_symbol, 'O')
        self.assertEqual(self.ai_o.opponent_symbol, 'X')
    
    def test_ai_returns_valid_move(self):
        """Test that AI always returns a valid move."""
        move = self.ai_x.get_move(self.board)
        self.assertIn(move, [(r, c) for r in range(3) for c in range(3)])
    
    def test_ai_returns_empty_cell(self):
        """Test that AI returns an empty cell."""
        self.board.set_cell(0, 0, 'X')
        self.board.set_cell(1, 1, 'O')
        
        move = self.ai_x.get_move(self.board)
        row, col = move
        self.assertTrue(self.board.is_empty(row, col))
    
    def test_ai_winning_move(self):
        """Test that AI takes winning move when available."""
        # Setup board where AI (X) can win
        self.board.set_cell(0, 0, 'X')
        self.board.set_cell(0, 1, 'X')
        # Winning move at (0, 2)
        
        move = self.ai_x.get_move(self.board)
        self.assertEqual(move, (0, 2))
    
    def test_ai_blocking_move(self):
        """Test that AI blocks opponent's winning move."""
        # Setup board where opponent (O) can win
        self.board.set_cell(0, 0, 'O')
        self.board.set_cell(0, 1, 'O')
        # Opponent's winning move at (0, 2)
        
        move = self.ai_o.get_move(self.board)
        self.assertEqual(move, (0, 2))
    
    def test_easy_difficulty_random(self):
        """Test easy difficulty returns random moves."""
        ai_easy = AIPlayer('X', 'easy')
        
        # Mock random to return predictable result
        with patch('random.choice') as mock_choice:
            mock_choice.return_value = (1, 1)
            move = ai_easy.get_move(self.board)
            self.assertEqual(move, (1, 1))
    
    def test_medium_difficulty_prioritizes_win(self):
        """Test medium difficulty prioritizes winning moves."""
        ai_medium = AIPlayer('X', 'medium')
        
        # Setup winning opportunity
        self.board.set_cell(0, 0, 'X')
        self.board.set_cell(0, 1, 'X')
        
        move = ai_medium.get_move(self.board)
        self.assertEqual(move, (0, 2))
    
    def test_medium_difficulty_blocks(self):
        """Test medium difficulty blocks opponent wins."""
        ai_medium = AIPlayer('O', 'medium')
        
        # Setup opponent's winning opportunity
        self.board.set_cell(0, 0, 'X')
        self.board.set_cell(0, 1, 'X')
        
        move = ai_medium.get_move(self.board)
        self.assertEqual(move, (0, 2))
    
    def test_hard_difficulty_optimal_play(self):
        """Test hard difficulty makes optimal moves."""
        ai_hard = AIPlayer('X', 'hard')
        
        # Center is generally best first move
        move = ai_hard.get_move(self.board)
        self.assertIn(move, [(0, 0), (1, 1), (0, 2), (2, 0), (2, 2)])
    
    def test_ai_with_full_board(self):
        """Test AI behavior when board is full."""
        # Fill the board
        for row in range(3):
            for col in range(3):
                self.board.set_cell(row, col, 'X')
        
        move = self.ai_x.get_move(self.board)
        self.assertEqual(move, (-1, -1))  # No valid moves
    
    def test_would_win_method(self):
        """Test the _would_win helper method."""
        self.board.set_cell(0, 0, 'X')
        self.board.set_cell(0, 1, 'X')
        
        result = self.ai_x._would_win(self.board, 0, 2, 'X')
        self.assertTrue(result)
        
        result = self.ai_x._would_win(self.board, 1, 1, 'X')
        self.assertFalse(result)


if __name__ == '__main__':
    unittest.main()