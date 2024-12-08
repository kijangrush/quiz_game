## Multiple Choice Quiz Game

A simple Python-based multiple-choice quiz game with score tracking and different categories.

### Features
- 🎯 Multiple categories (Python, General Knowledge, Science)
- 📊 Score tracking and percentage calculation
- 🔀 Randomized question order
- 🎮 Interactive command-line interface
- 🔄 Play multiple rounds

### How to Use

1. **Prerequisites**
   - Python 3.6 or higher installed on your system

2. **Running the Game**
   - Download all the Python files to the same directory
   - Run the game using:
     ```bash
     python main.py
     ```
   - Or alternatively:
     ```bash
     python quiz_game.py
     ```

3. **Game Instructions**
   - Choose a category from the available options
   - Answer questions by typing A, B, C, or D
   - View your score and percentage at the end
   - Choose to play again or exit

4. **File Structure**
   - `quiz_data.py` - Contains all quiz questions organized by categories
   - `quiz_game.py` - Main game logic and QuizGame class
   - `main.py` - Entry point with error handling
   - `requirements.txt` - Dependency list (none required)

### Adding New Questions

To add more questions or categories, edit the `QUIZ_DATA` dictionary in `quiz_data.py`:

```python
"new_category": [
    {
        "question": "Your question here?",
        "options": ["A. Option 1", "B. Option 2", "C. Option 3", "D. Option 4"],
        "correct_answer": "A"  # or B, C, D
    }
]
```

### Customization

You can easily:
- Add more categories and questions
- Modify the scoring system
- Change the difficulty levels
- Add timers for each question
- Implement user profiles

Enjoy playing! 🎮