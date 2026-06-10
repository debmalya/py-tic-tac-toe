"""Main entry point for Tic-Tac-Toe game."""

from game import TicTacToeGame
from player import HumanPlayer
from ai_player import AIPlayer


def main():
    """Run the Tic-Tac-Toe game."""
    print("Welcome to Tic-Tac-Toe!")
    print("=" * 30)
    
    # Game mode selection
    while True:
        print("\nSelect game mode:")
        print("1. Human vs Human")
        print("2. Human vs AI (Easy)")
        print("3. Human vs AI (Medium)")
        print("4. Human vs AI (Hard)")
        print("5. Exit")
        
        choice = input("Enter your choice (1-5): ").strip()
        
        if choice == '5':
            print("Thanks for playing!")
            break
        
        if choice == '1':
            game = TicTacToeGame(HumanPlayer('X'), HumanPlayer('O'))
            play_game(game)
        elif choice in ['2', '3', '4']:
            difficulty = { '2': 'easy', '3': 'medium', '4': 'hard' }[choice]
            game = TicTacToeGame(HumanPlayer('X'), AIPlayer('O', difficulty))
            print(f"\nYou are playing as X against AI ({difficulty} difficulty)")
            play_game(game)
        else:
            print("Invalid choice. Please try again.")


def play_game(game: TicTacToeGame) -> None:
    """Run a single game session."""
    while not game.is_game_over:
        print("\n" + "=" * 30)
        print(game.board)
        print(f"\n{game.current_player}'s turn")
        
        # For AI player, get move automatically
        from ai_player import AIPlayer
        if isinstance(game.current_player, AIPlayer):
            row, col = game.current_player.get_move(game.board)
            print(f"AI plays: ({row}, {col})")
        else:
            # For human player, get input
            while True:
                try:
                    move_input = input("Enter row and column (0-2, space separated): ")
                    row_str, col_str = move_input.split()
                    row, col = int(row_str), int(col_str)
                    break
                except (ValueError, IndexError):
                    print("Invalid input. Please enter two numbers between 0-2 separated by space.")
        
        if game.play_turn(row, col):
            # Check game over conditions
            state = game.get_game_state()
            if state['winner']:
                print("\n" + "=" * 30)
                print(game.board)
                print(f"\n🏆 Player {state['winner']} wins! 🏆")
            elif state['is_draw']:
                print("\n" + "=" * 30)
                print(game.board)
                print("\n📊 It's a draw! 📊")
    
    # Ask for rematch
    print("\n" + "=" * 30)
    rematch = input("Play again? (y/n): ").strip().lower()
    if rematch == 'y':
        game.reset()
        play_game(game)


if __name__ == "__main__":
    main()