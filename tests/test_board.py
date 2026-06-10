"""Unit tests for Board class."""

import unittest
from src.board import Board


class TestBoard(unittest.TestCase):
    """Test cases for Board functionality."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.board = Board()
    
    def test_initial_board_is_empty(self):
        """Test that new board has all empty cells."""
        for row in range(3):
            for col in range(3):
                self.assertIsNone(self.board.get_cell(row, col))
    
    def test_set_and_get_cell(self):
        """Test setting and getting cell values."""
        self.board.set_cell(0, 0, 'X')
        self.assertEqual(self.board.get_cell(0, 0), 'X')
        
        self.board.set_cell(1, 1, 'O')
        self.assertEqual(self.board.get_cell(1, 1), 'O')
    
    def test_cannot_overwrite_cell(self):
        """Test that setting an occupied cell raises ValueError."""
        self.board.set_cell(0, 0, 'X')
        with self.assertRaises(ValueError):
            self.board.set_cell(0, 0, 'O')
    
    def test_invalid_coordinates_raise_error(self):
        """Test that invalid coordinates raise ValueError."""
        with self.assertRaises(ValueError):
            self.board.get_cell(3, 0)
        with self.assertRaises(ValueError):
            self.board.set_cell(0, 3, 'X')
    
    def test_invalid_symbol_raises_error(self):
        """Test that invalid symbols raise ValueError."""
        with self.assertRaises(ValueError):
            self.board.set_cell(0, 0, 'A')
    
    def test_is_empty(self):
        """Test is_empty method."""
        self.assertTrue(self.board.is_empty(0, 0))
        self.board.set_cell(0, 0, 'X')
        self.assertFalse(self.board.is_empty(0, 0))
    
    def test_is_full(self):
        """Test is_full method."""
        self.assertFalse(self.board.is_full())
        
        # Fill the board
        for row in range(3):
            for col in range(3):
                self.board.set_cell(row, col, 'X')
        
        self.assertTrue(self.board.is_full())
    
    def test_get_empty_cells(self):
        """Test getting list of empty cells."""
        empty_cells = self.board.get_empty_cells()
        self.assertEqual(len(empty_cells), 9)
        
        self.board.set_cell(0, 0, 'X')
        self.board.set_cell(1, 1, 'O')
        empty_cells = self.board.get_empty_cells()
        self.assertEqual(len(empty_cells), 7)
        self.assertNotIn((0, 0), empty_cells)
        self.assertNotIn((1, 1), empty_cells)
    
    def test_winner_row(self):
        """Test winner detection for rows."""
        # Fill first row with X
        for col in range(3):
            self.board.set_cell(0, col, 'X')
        
        self.assertEqual(self.board.get_winner(), 'X')
    
    def test_winner_column(self):
        """Test winner detection for columns."""
        # Fill first column with O
        for row in range(3):
            self.board.set_cell(row, 0, 'O')
        
        self.assertEqual(self.board.get_winner(), 'O')
    
    def test_winner_diagonal(self):
        """Test winner detection for diagonals."""
        # Fill main diagonal with X
        for i in range(3):
            self.board.set_cell(i, i, 'X')
        
        self.assertEqual(self.board.get_winner(), 'X')
        
        # Reset board
        self.board.clear()
        
        # Fill anti-diagonal with O
        for i in range(3):
            self.board.set_cell(i, 2 - i, 'O')
        
        self.assertEqual(self.board.get_winner(), 'O')
    
    def test_no_winner(self):
        """Test that no winner is detected when there is none."""
        self.board.set_cell(0, 0, 'X')
        self.board.set_cell(0, 1, 'O')
        self.board.set_cell(1, 0, 'O')
        self.board.set_cell(1, 1, 'X')
        
        self.assertIsNone(self.board.get_winner())
    
    def test_is_draw(self):
        """Test draw detection."""
        # Create a draw scenario
        moves = [
            (0, 0, 'X'), (0, 1, 'O'), (0, 2, 'X'),
            (1, 0, 'O'), (1, 1, 'X'), (1, 2, 'O'),
            (2, 0, 'O'), (2, 1, 'X'), (2, 2, 'O')
        ]
        
        for row, col, symbol in moves:
            self.board.set_cell(row, col, symbol)
        
        self.assertTrue(self.board.is_draw())
        self.assertIsNone(self.board.get_winner())
    
    def test_clear_board(self):
        """Test clearing the board."""
        self.board.set_cell(0, 0, 'X')
        self.board.set_cell(1, 1, 'O')
        self.board.clear()
        
        for row in range(3):
            for col in range(3):
                self.assertIsNone(self.board.get_cell(row, col))
    
    def test_board_string_representation(self):
        """Test string representation of board."""
        expected_empty = "  |   |  \n---------\n  |   |  \n---------\n  |   |  "
        self.assertEqual(str(self.board), expected_empty)
        
        self.board.set_cell(0, 0, 'X')
        expected_partial = "X |   |  \n---------\n  |   |  \n---------\n  |   |  "
        self.assertEqual(str(self.board), expected_partial)


if __name__ == '__main__':
    unittest.main()