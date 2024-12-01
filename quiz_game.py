"""
Main quiz game module
"""

from quiz_data import QUIZ_DATA
import random

class QuizGame:
    def __init__(self):
        self.score = 0
        self.total_questions = 0
        
    def display_categories(self):
        """Display available quiz categories"""
        print("\n" + "="*50)
        print("          WELCOME TO THE QUIZ GAME!")
        print("="*50)
        print("\nAvailable Categories:")
        categories = list(QUIZ_DATA.keys())
        for i, category in enumerate(categories, 1):
            print(f"{i}. {category.title()}")
        return categories
    
    def get_user_choice(self, categories):
        """Get user's category choice"""
        while True:
            try:
                choice = int(input(f"\nChoose a category (1-{len(categories)}): "))
                if 1 <= choice <= len(categories):
                    return categories[choice - 1]
                else:
                    print(f"Please enter a number between 1 and {len(categories)}")
            except ValueError:
                print("Please enter a valid number!")
    
    def ask_question(self, question_data):
        """Ask a single question and return if answer was correct"""
        print(f"\n{question_data['question']}")
        for option in question_data['options']:
            print(f"  {option}")
        
        while True:
            user_answer = input("\nYour answer (A/B/C/D): ").upper().strip()
            if user_answer in ['A', 'B', 'C', 'D']:
                break
            print("Please enter A, B, C, or D!")
        
        correct = user_answer == question_data['correct_answer']
        
        if correct:
            print("✅ Correct!")
            return True
        else:
            print(f"❌ Wrong! The correct answer was {question_data['correct_answer']}")
            return False
    
    def run_quiz(self, category):
        """Run the quiz for selected category"""
        questions = QUIZ_DATA[category]
        random.shuffle(questions)  # Shuffle questions for variety
        
        print(f"\n{'='*40}")
        print(f"  {category.upper()} QUIZ")
        print(f"{'='*40}")
        
        for i, question_data in enumerate(questions, 1):
            print(f"\nQuestion {i}:")
            if self.ask_question(question_data):
                self.score += 1
            self.total_questions += 1
    
    def display_score(self):
        """Display final score"""
        print(f"\n{'='*40}")
        print("           QUIZ COMPLETED!")
        print(f"{'='*40}")
        print(f"Your final score: {self.score}/{self.total_questions}")
        percentage = (self.score / self.total_questions) * 100
        print(f"Percentage: {percentage:.1f}%")
        
        if percentage >= 80:
            print("🎉 Excellent! You're a quiz master!")
        elif percentage >= 60:
            print("👍 Good job! Well done!")
        else:
            print("💪 Keep practicing! You'll get better!")
    
    def play_again(self):
        """Ask if user wants to play again"""
        while True:
            choice = input("\nWould you like to play again? (y/n): ").lower().strip()
            if choice in ['y', 'yes']:
                return True
            elif choice in ['n', 'no']:
                return False
            else:
                print("Please enter 'y' for yes or 'n' for no!")
    
    def start_game(self):
        """Main game loop"""
        print("Welcome to the Multiple Choice Quiz Game!")
        
        while True:
            # Reset score for new game
            self.score = 0
            self.total_questions = 0
            
            # Display categories and get user choice
            categories = self.display_categories()
            selected_category = self.get_user_choice(categories)
            
            # Run the quiz
            self.run_quiz(selected_category)
            
            # Display results
            self.display_score()
            
            # Ask to play again
            if not self.play_again():
                print("\nThank you for playing! Goodbye! 👋")
                break

if __name__ == "__main__":
    game = QuizGame()
    game.start_game()