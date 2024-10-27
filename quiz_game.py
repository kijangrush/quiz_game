"""
Main quiz game module with game logic and score tracking
"""

import random
from quiz_data import QUIZ_DATA

class QuizGame:
    def __init__(self):
        self.score = 0
        self.total_questions = 0
        
    def display_categories(self):
        """Display available quiz categories"""
        print("\n" + "="*50)
        print("🎯 WELCOME TO THE MULTIPLE-CHOICE QUIZ GAME!")
        print("="*50)
        print("\nAvailable Categories:")
        categories = list(QUIZ_DATA.keys())
        for i, category in enumerate(categories, 1):
            print(f"{i}. {category.title()} ({len(QUIZ_DATA[category])} questions)")
        return categories
    
    def select_category(self, categories):
        """Let user select a category"""
        while True:
            try:
                choice = int(input(f"\nSelect a category (1-{len(categories)}): "))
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
            else:
                print("Please enter A, B, C, or D")
        
        correct = user_answer == question_data['correct_answer']
        
        if correct:
            print("✅ Correct!")
            self.score += 1
        else:
            print(f"❌ Wrong! The correct answer was {question_data['correct_answer']}")
        
        self.total_questions += 1
        return correct
    
    def run_quiz(self, category):
        """Run the quiz for selected category"""
        questions = QUIZ_DATA[category].copy()
        random.shuffle(questions)  # Shuffle questions for variety
        
        print(f"\n{'='*40}")
        print(f"📚 {category.upper()} QUIZ")
        print(f"{'='*40}")
        
        for question in questions:
            self.ask_question(question)
            print("-" * 40)
    
    def display_score(self):
        """Display final score"""
        print(f"\n🎊 QUIZ COMPLETED!")
        print(f"📊 Your Score: {self.score}/{self.total_questions}")
        percentage = (self.score / self.total_questions) * 100 if self.total_questions > 0 else 0
        print(f"📈 Percentage: {percentage:.1f}%")
        
        if percentage >= 80:
            print("🏆 Excellent! You're a quiz master!")
        elif percentage >= 60:
            print("👍 Good job! Keep learning!")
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
                print("Please enter 'y' for yes or 'n' for no")

def main():
    """Main game loop"""
    while True:
        game = QuizGame()
        categories = game.display_categories()
        selected_category = game.select_category(categories)
        game.run_quiz(selected_category)
        game.display_score()
        
        if not game.play_again():
            print("\nThanks for playing! 👋")
            break

if __name__ == "__main__":
    main()