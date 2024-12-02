"""
Main entry point for the Quiz Game
"""

from quiz_game import QuizGame

def main():
    """Main function to start the quiz game"""
    try:
        game = QuizGame()
        game.start_game()
    except KeyboardInterrupt:
        print("\n\nGame interrupted. Thanks for playing!")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()