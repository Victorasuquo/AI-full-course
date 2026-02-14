# 🎮 Project 3: Number Guessing Game Plus

## 📋 Overview
An interactive number guessing game that demonstrates control flow, loops, functions, and input validation in Python.

## 🚀 How to Run
```bash
cd project_03_number_guessing_game_plus
python number_guessing_game.py
```

## 🎯 Features
- **4 Difficulty Levels**: Easy, Medium, Hard, Expert
- **Temperature Hints**: Feedback on how close your guess is (🔥 hot, ❄️ cold)
- **Smart Hints**: Request hints (even/odd, range, digit sum)
- **Scoring System**: Based on attempts, time, and difficulty
- **Statistics**: Track wins, averages, and best scores across games
- **Input Validation**: Handles bad input gracefully

## 🎮 Game Commands
| Command | Action |
|---------|--------|
| Number  | Make a guess |
| `h`     | Request a hint (limited per game) |
| `q`     | Quit current game |

## 📊 Difficulty Settings
| Level  | Range    | Attempts | Hints |
|--------|----------|----------|-------|
| Easy   | 1-50     | 10       | 3     |
| Medium | 1-100    | 7        | 2     |
| Hard   | 1-500    | 10       | 1     |
| Expert | 1-1000   | 10       | 0     |

## 🏆 Scoring
- **Base**: 1000 points for winning
- **Attempt bonus**: +100 per unused attempt
- **Time penalty**: -5 per second taken
- **Difficulty multiplier**: Easy ×1, Medium ×1.5, Hard ×2, Expert ×3
- **Minimum**: 100 points for any win

## 🧪 Test Cases
1. ✅ Start game → select difficulty → plays correctly
2. ✅ Enter invalid input → shows error, doesn't count as attempt
3. ✅ Enter out-of-range number → warns and re-prompts
4. ✅ Request hint → shows hint, doesn't count as attempt
5. ✅ Win → shows score, updates statistics
6. ✅ Lose → reveals number, shows all guesses
7. ✅ View statistics → shows cumulative stats
8. ✅ Quit mid-game → reveals number

## 📝 Concepts Demonstrated
- `if/elif/else` chains for feedback and validation
- `while True` with `break` for game loop
- `continue` for skipping invalid input
- Functions with parameters and return values
- Dictionary for game configuration
- `random` and `time` modules
- f-strings for formatted output

## 📊 Grading Rubric
| Criteria | Points |
|----------|--------|
| Game loop works correctly | 20 |
| Input validation complete | 15 |
| All 4 difficulty levels work | 15 |
| Hint system works | 10 |
| Temperature feedback accurate | 10 |
| Scoring system correct | 10 |
| Statistics tracking | 10 |
| Code organization (functions) | 5 |
| Docstrings and comments | 5 |
| **Total** | **100** |
