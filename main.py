"""
Main entry point for the Quiz Game
"""

from quiz_game import QuizGame

def main():
    game = QuizGame()
    
    while True:
        # Display categories and get user choice
        game.display_categories()
        selected_category = game.get_user_category_choice()
        
        # Run the quiz
        game.run_quiz(selected_category)
        
        # Show final score
        game.display_final_score()
        
        # Ask if user wants to play again
        play_again = input("\nWould you like to play again? (y/n): ").lower().strip()
        if play_again not in ['y', 'yes']:
            print("\nThanks for playing! Goodbye! 👋")
            break

if __name__ == "__main__":
    main()