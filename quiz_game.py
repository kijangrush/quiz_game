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
        print("🎯 WELCOME TO THE MULTIPLE-CHOICE QUIZ GAME!")
        print("="*50)
        print("\nAvailable Categories:")
        for i, category in enumerate(QUIZ_DATA.keys(), 1):
            print(f"{i}. {category.title()}")
    
    def get_user_category_choice(self):
        """Get and validate user's category choice"""
        while True:
            try:
                choice = int(input(f"\nChoose a category (1-{len(QUIZ_DATA)}): "))
                if 1 <= choice <= len(QUIZ_DATA):
                    return list(QUIZ_DATA.keys())[choice - 1]
                else:
                    print(f"Please enter a number between 1 and {len(QUIZ_DATA)}")
            except ValueError:
                print("Please enter a valid number!")
    
    def ask_question(self, question_data, question_number):
        """Ask a single question and get user's answer"""
        print(f"\n{'='*40}")
        print(f"Question {question_number}: {question_data['question']}")
        print('='*40)
        
        for option in question_data['options']:
            print(option)
        
        while True:
            user_answer = input("\nYour answer (A/B/C/D): ").upper().strip()
            if user_answer in ['A', 'B', 'C', 'D']:
                return user_answer
            else:
                print("Please enter A, B, C, or D!")
    
    def check_answer(self, user_answer, correct_answer, question_data):
        """Check if the answer is correct and update score"""
        if user_answer == correct_answer:
            print("✅ Correct! Well done!")
            self.score += 1
            return True
        else:
            print(f"❌ Incorrect! The correct answer was {correct_answer}")
            return False
    
    def run_quiz(self, category):
        """Run the quiz for the selected category"""
        questions = QUIZ_DATA[category]
        self.total_questions = len(questions)
        self.score = 0
        
        print(f"\n🎯 Starting {category.title()} Quiz!")
        print(f"Total questions: {self.total_questions}")
        
        # Shuffle questions for variety
        random.shuffle(questions)
        
        for i, question_data in enumerate(questions, 1):
            user_answer = self.ask_question(question_data, i)
            self.check_answer(user_answer, question_data['correct_answer'], question_data)
    
    def display_final_score(self):
        """Display the final score and performance"""
        print("\n" + "="*50)
        print("📊 QUIZ COMPLETED!")
        print("="*50)
        
        percentage = (self.score / self.total_questions) * 100
        
        print(f"Final Score: {self.score}/{self.total_questions}")
        print(f"Percentage: {percentage:.1f}%")
        
        if percentage == 100:
            print("🎉 Perfect! You're a genius!")
        elif percentage >= 80:
            print("👍 Excellent work!")
        elif percentage >= 60:
            print("😊 Good job!")
        else:
            print("💪 Keep practicing!")