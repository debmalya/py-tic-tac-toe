"""Unit tests for TicTacToeGame class."""

import unittest
from src.game import TicTacToeGame
from src.player import HumanPlayer


class TestTicTacToeGame(unittest.TestCase):
    """Test cases for game logic."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.player1 = HumanPlayer('X')
        self.player2 = HumanPlayer('O')
        self.game = TicTacToeGame(self.player1, self.player2)
    
    def test_initial_state(self):
        """Test initial game state."""
        self.assertFalse(self.game.is_game_over)
        self.assertIsNone(self.game.winner)
        self.assertEqual(self.game.current_player.symbol, 'X')
    
    def test_make_valid_move(self):
        """Test making a valid move."""
        result = self.game.make_move(0, 0)
        self.assertTrue(result)
        self.assertEqual(self.game.board.get_cell(0, 0), 'X')
        self.assertEqual(self.game.current_player.symbol, 'O')  # Switched to player 2
    
    def test_make_invalid_move(self):
        """Test making an invalid move."""
        self.game.make_move(0, 0)
        result = self.game.make_move(0, 0)  # Try to overwrite
        self.assertFalse(result)  # Move rejected
        self.assertEqual(self.game.current_player.symbol, 'O')  # Still player 2's turn
    
    def test_cannot_move_after_game_over(self):
        """Test that moves cannot be made after game is over."""
        # Create a winning scenario
        self.game.make_move(0, 0)  # X
        self.game.make_move(1, 1)  # O
        self.game.make_move(0, 1)  # X
        self.game.make_move(1, 0)  # O
        self.game.make_move(0, 2)  # X - wins
        
        self.assertTrue(self.game.is_game_over)
        
        with self.assertRaises(ValueError):
            self.game.make_move(2, 2)  # Should raise exception
    
    def test_win_detection(self):
        """Test win detection in game."""
        self.game.make_move(0, 0)  # X
        self.game.make_move(1, 0)  # O
        self.game.make_move(0, 1)  # X
        self.game.make_move(1, 1)  # O
        self.game.make_move(0, 2)  # X - wins
        
        self.assertTrue(self.game.is_game_over)
        self.assertEqual(self.game.winner, 'X')
    
    def test_draw_detection(self):
        """Test draw detection in game."""
        # Create a draw scenario
        moves = [
            (0, 0), (0, 1), (0, 2),
            (1, 0), (1, 1), (1, 2),
            (2, 0), (2, 1), (2, 2)
        ]
        
        for i, (row, col) in enumerate(moves):
            self.game.make_move(row, col)
        
        self.assertTrue(self.game.is_game_over)
        self.assertTrue(self.game.board.is_draw())
        self.assertIsNone(self.game.winner)
    
    def test_reset_game(self):
        """Test resetting the game."""
        self.game.make_move(0, 0)  # X
        self.game.make_move(0, 1)  # O
        self.game.reset()
        
        self.assertFalse(self.game.is_game_over)
        self.assertIsNone(self.game.winner)
        self.assertEqual(self.game.current_player.symbol, 'X')
        
        # Board should be empty
        for row in range(3):
            for col in range(3):
                self.assertIsNone(self.game.board.get_cell(row, col))
    
    def test_get_game_state(self):
        """Test game state information."""
        state = self.game.get_game_state()
        self.assertIn('board', state)
        self.assertIn('board_grid', state)
        self.assertIn('current_player', state)
        self.assertIn('winner', state)
        self.assertIn('is_game_over', state)
        self.assertIn('is_draw', state)
        
        self.assertEqual(state['current_player'], 'X')
        self.assertFalse(state['is_game_over'])
    
    def test_turn_management(self):
        """Test that turns alternate correctly."""
        self.assertEqual(self.game.current_player.symbol, 'X')
        self.game.make_move(0, 0)
        self.assertEqual(self.game.current_player.symbol, 'O')
        self.game.make_move(0, 1)
        self.assertEqual(self.game.current_player.symbol, 'X')
    
    def test_play_turn_method(self):
        """Test play_turn method."""
        result = self.game.play_turn(0, 0)
        self.assertTrue(result)
        self.assertEqual(self.game.board.get_cell(0, 0), 'X')


if __name__ == '__main__':
    unittest.main()