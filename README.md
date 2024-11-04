# Multiple-Choice Quiz Game

A simple Python-based multiple-choice quiz game with score tracking and different categories.

## Features

- 🎯 Multiple categories (Python, General Knowledge, Science)
- 📊 Score tracking with percentage
- 🏆 Performance feedback
- 🔀 Randomized question order
- ♻️ Play multiple rounds

## How to Use

### Prerequisites
- Python 3.6 or higher

### Installation & Running

1. **Save all files** in the same directory:
   - `quiz_data.py`
   - `quiz_game.py` 
   - `run_quiz.py`

2. **Run the game** using one of these methods:

   **Method 1 (Recommended):**
   ```bash
   python run_quiz.py
   ```

   **Method 2:**
   ```bash
   python quiz_game.py
   ```

### Game Instructions

1. **Start the game** - The program will display available categories
2. **Select a category** - Choose by entering the corresponding number
3. **Answer questions** - For each question, enter A, B, C, or D
4. **View your score** - See your final score and percentage after completing the quiz
5. **Play again** - Choose to play another round or exit

### File Structure

- `quiz_data.py` - Contains all quiz questions organized by categories
- `quiz_game.py` - Main game logic with QuizGame class
- `run_quiz.py` - Simple runner script to start the game

### Customization

You can easily add more questions or categories by editing `quiz_data.py`. Follow the same format:

```python
"new_category": [
    {
        "question": "Your question here?",
        "options": ["A) Option 1", "B) Option 2", "C) Option 3", "D) Option 4"],
        "correct_answer": "A"  # or B, C, D
    }
]
```

Enjoy the quiz! 🎉