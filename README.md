## Multiple-Choice Quiz Game

A simple Python-based multiple-choice quiz game with score tracking and different categories.

### Features
- 🎯 Multiple categories (Science, History, Geography)
- 📊 Score tracking and performance evaluation
- 🔀 Randomized question order
- ♻️ Play multiple rounds
- ✅ Input validation

### How to Use

1. **Prerequisites**
   - Python 3.6 or higher installed on your system

2. **Running the Game**
   - Download all the Python files to the same directory
   - Run the main script:
     ```bash
     python main.py
     ```

3. **Game Flow**
   - The game will display available categories
   - Choose a category by entering the corresponding number
   - Answer questions by typing A, B, C, or D
   - After completing the quiz, you'll see your score and performance
   - Choose to play again or exit

4. **Files Structure**
   - `quiz_data.py` - Contains all questions and answers organized by categories
   - `quiz_game.py` - Main game logic and quiz engine
   - `main.py` - Entry point to run the game
   - `requirements.txt` - Project dependencies (none required)

### Adding New Questions

To add more questions or categories, edit the `QUIZ_DATA` dictionary in `quiz_data.py`:

```python
"new_category": [
    {
        "question": "Your question here?",
        "options": ["A) Option 1", "B) Option 2", "C) Option 3", "D) Option 4"],
        "correct_answer": "A"  # or B, C, D
    }
]
```

### Customization

You can easily:
- Add more categories and questions
- Modify the scoring system
- Change the performance messages
- Add timers or difficulty levels

Enjoy the quiz game! 🎮