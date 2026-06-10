"""Board module for Tic-Tac-Toe game."""

from typing import List, Optional, Tuple


class Board:
    """Represents the Tic-Tac-Toe game board."""
    
    def __init__(self) -> None:
        """Initialize an empty 3x3 board."""
        self._grid: List[List[Optional[str]]] = [[None for _ in range(3)] for _ in range(3)]
    
    def get_cell(self, row: int, col: int) -> Optional[str]:
        """
        Get the value at a specific cell.
        
        Args:
            row: Row index (0-2)
            col: Column index (0-2)
            
        Returns:
            'X', 'O', or None if empty
        """
        self._validate_coordinates(row, col)
        return self._grid[row][col]
    
    def set_cell(self, row: int, col: int, value: str) -> None:
        """
        Set a cell to a specific value.
        
        Args:
            row: Row index (0-2)
            col: Column index (0-2)
            value: 'X' or 'O'
            
        Raises:
            ValueError: If cell is already occupied or coordinates invalid
        """
        self._validate_coordinates(row, col)
        self._validate_value(value)
        
        if self._grid[row][col] is not None:
            raise ValueError(f"Cell ({row}, {col}) is already occupied")
        
        self._grid[row][col] = value
    
    def is_empty(self, row: int, col: int) -> bool:
        """Check if a cell is empty."""
        self._validate_coordinates(row, col)
        return self._grid[row][col] is None
    
    def is_full(self) -> bool:
        """Check if the board is completely filled."""
        return all(cell is not None for row in self._grid for cell in row)
    
    def get_empty_cells(self) -> List[Tuple[int, int]]:
        """Get list of all empty cell coordinates."""
        empty_cells = []
        for row in range(3):
            for col in range(3):
                if self.is_empty(row, col):
                    empty_cells.append((row, col))
        return empty_cells
    
    def clear(self) -> None:
        """Reset the board to empty state."""
        self._grid = [[None for _ in range(3)] for _ in range(3)]
    
    def get_winner(self) -> Optional[str]:
        """
        Check if there's a winner.
        
        Returns:
            'X', 'O', or None if no winner yet
        """
        # Check rows and columns
        for i in range(3):
            # Row i
            if self._grid[i][0] and all(self._grid[i][j] == self._grid[i][0] for j in range(3)):
                return self._grid[i][0]
            # Column i
            if self._grid[0][i] and all(self._grid[j][i] == self._grid[0][i] for j in range(3)):
                return self._grid[0][i]
        
        # Check diagonals
        if self._grid[0][0] and all(self._grid[i][i] == self._grid[0][0] for i in range(3)):
            return self._grid[0][0]
        
        if self._grid[0][2] and all(self._grid[i][2 - i] == self._grid[0][2] for i in range(3)):
            return self._grid[0][2]
        
        return None
    
    def is_draw(self) -> bool:
        """Check if the game is a draw."""
        return self.is_full() and self.get_winner() is None
    
    def __str__(self) -> str:
        """Return a string representation of the board."""
        rows = []
        for row in self._grid:
            row_str = " | ".join([cell if cell is not None else " " for cell in row])
            rows.append(row_str)
        return "\n---------\n".join(rows)
    
    def _validate_coordinates(self, row: int, col: int) -> None:
        """Validate row and column coordinates."""
        if not (0 <= row < 3 and 0 <= col < 3):
            raise ValueError(f"Invalid coordinates: ({row}, {col}). Must be between 0-2.")
    
    def _validate_value(self, value: str) -> None:
        """Validate player symbol."""
        if value not in ('X', 'O'):
            raise ValueError(f"Invalid value: {value}. Must be 'X' or 'O'.")