"""
===========================================================
🎮 PROJECT 3: NUMBER GUESSING GAME PLUS
===========================================================
A feature-rich number guessing game demonstrating:
  - Control flow (if/elif/else)
  - While loops with break/continue
  - Functions with parameters and return values
  - Input validation
  - Game state management
===========================================================
"""

import random
import time


# =========================================================
# GAME CONFIGURATION
# =========================================================
DIFFICULTIES = {
    "easy":   {"range": (1, 50),   "attempts": 10, "hints": 3},
    "medium": {"range": (1, 100),  "attempts": 7,  "hints": 2},
    "hard":   {"range": (1, 500),  "attempts": 10, "hints": 1},
    "expert": {"range": (1, 1000), "attempts": 10, "hints": 0},
}


# =========================================================
# HELPER FUNCTIONS
# =========================================================
def display_banner():
    """Display the game title banner."""
    print("\n" + "=" * 50)
    print("   🎯  NUMBER GUESSING GAME PLUS  🎯")
    print("=" * 50)


def get_difficulty():
    """Let the player choose difficulty level."""
    print("\n📊 Choose difficulty:")
    for name, config in DIFFICULTIES.items():
        lo, hi = config["range"]
        print(f"  [{name[0].upper()}] {name.capitalize():8s} — "
              f"Range: {lo}-{hi}, "
              f"Attempts: {config['attempts']}, "
              f"Hints: {config['hints']}")
    
    while True:
        choice = input("\nYour choice (e/m/h/x): ").strip().lower()
        for name in DIFFICULTIES:
            if choice == name[0]:
                return name
        print("❌ Invalid choice. Try again.")


def generate_hint(secret, low, high, hints_left):
    """Generate a helpful hint based on remaining hints."""
    if hints_left <= 0:
        return "No hints remaining!"
    
    hints = [
        f"The number is {'even' if secret % 2 == 0 else 'odd'}",
        f"The number is {'greater' if secret > (low + high) // 2 else 'less'} "
        f"than {(low + high) // 2}",
        f"The digit sum is {sum(int(d) for d in str(secret))}",
        f"The number {'is' if secret % 5 == 0 else 'is NOT'} divisible by 5",
        f"The first digit is {str(secret)[0]}",
    ]
    return random.choice(hints)


def get_guess(low, high, attempt, max_attempts):
    """Get and validate a guess from the player."""
    while True:
        prompt = f"\n[{attempt}/{max_attempts}] Guess ({low}-{high}): "
        user_input = input(prompt).strip()
        
        # Special commands
        if user_input.lower() == 'h':
            return 'hint'
        if user_input.lower() == 'q':
            return 'quit'
        
        # Validate number
        try:
            guess = int(user_input)
        except ValueError:
            print("❌ Enter a number, 'h' for hint, or 'q' to quit.")
            continue
        
        if guess < low or guess > high:
            print(f"❌ Out of range! Enter a number between {low} and {high}.")
            continue
        
        return guess


def give_feedback(guess, secret, low, high):
    """Give feedback on the guess with temperature hints."""
    diff = abs(guess - secret)
    total_range = high - low
    
    if diff == 0:
        return "correct"
    
    # Temperature-based hints
    percentage = diff / total_range * 100
    
    direction = "📈 Higher!" if guess < secret else "📉 Lower!"
    
    if percentage <= 5:
        temperature = "🔥 BURNING HOT!"
    elif percentage <= 15:
        temperature = "♨️  Very warm!"
    elif percentage <= 30:
        temperature = "🌤️  Warm"
    elif percentage <= 50:
        temperature = "❄️  Cold"
    else:
        temperature = "🧊 Freezing cold!"
    
    return f"{direction} {temperature}"


def calculate_score(attempts_used, max_attempts, time_taken, difficulty):
    """Calculate score based on performance."""
    base_score = 1000
    
    # Fewer attempts = higher score
    attempt_bonus = (max_attempts - attempts_used) * 100
    
    # Faster = higher score
    time_penalty = min(int(time_taken) * 5, 300)
    
    # Difficulty multiplier
    multipliers = {"easy": 1.0, "medium": 1.5, "hard": 2.0, "expert": 3.0}
    multiplier = multipliers.get(difficulty, 1.0)
    
    score = int((base_score + attempt_bonus - time_penalty) * multiplier)
    return max(score, 100)  # Minimum 100 for winning


def display_stats(stats):
    """Display game statistics."""
    print("\n" + "=" * 50)
    print("   📊  GAME STATISTICS  📊")
    print("=" * 50)
    
    if not stats:
        print("  No games played yet!")
        return
    
    wins = sum(1 for s in stats if s["won"])
    total = len(stats)
    
    print(f"  Games Played: {total}")
    print(f"  Wins: {wins} / {total} ({wins/total*100:.0f}%)")
    
    if wins > 0:
        win_stats = [s for s in stats if s["won"]]
        avg_attempts = sum(s["attempts"] for s in win_stats) / wins
        best_score = max(s["score"] for s in win_stats)
        avg_time = sum(s["time"] for s in win_stats) / wins
        
        print(f"  Average Attempts (wins): {avg_attempts:.1f}")
        print(f"  Best Score: {best_score}")
        print(f"  Average Time (wins): {avg_time:.1f}s")
    
    print("=" * 50)


# =========================================================
# MAIN GAME LOOP
# =========================================================
def play_round(difficulty):
    """Play one round of the guessing game."""
    config = DIFFICULTIES[difficulty]
    low, high = config["range"]
    max_attempts = config["attempts"]
    hints_left = config["hints"]
    
    secret = random.randint(low, high)
    attempt = 0
    guesses = []
    
    print(f"\n🎲 I'm thinking of a number between {low} and {high}.")
    print(f"   You have {max_attempts} attempts and {hints_left} hints.")
    print(f"   Type 'h' for a hint, 'q' to quit.\n")
    
    start_time = time.time()
    
    while attempt < max_attempts:
        attempt += 1
        guess = get_guess(low, high, attempt, max_attempts)
        
        # Handle special commands
        if guess == 'quit':
            print(f"\n👋 The number was {secret}. Better luck next time!")
            return {"won": False, "attempts": attempt, "score": 0,
                    "time": time.time() - start_time}
        
        if guess == 'hint':
            hint = generate_hint(secret, low, high, hints_left)
            print(f"  💡 Hint: {hint}")
            hints_left -= 1
            attempt -= 1  # Don't count hint as an attempt
            continue
        
        guesses.append(guess)
        feedback = give_feedback(guess, secret, low, high)
        
        if feedback == "correct":
            elapsed = time.time() - start_time
            score = calculate_score(attempt, max_attempts, elapsed, difficulty)
            
            print(f"\n🎉 CORRECT! The number was {secret}!")
            print(f"   Attempts: {attempt}/{max_attempts}")
            print(f"   Time: {elapsed:.1f} seconds")
            print(f"   Score: {score} points")
            
            return {"won": True, "attempts": attempt, "score": score,
                    "time": elapsed}
        
        print(f"  {feedback}")
        
        # Show remaining attempts
        remaining = max_attempts - attempt
        if remaining > 0:
            print(f"  ({remaining} attempts remaining)")
    
    # Out of attempts
    elapsed = time.time() - start_time
    print(f"\n😢 Out of attempts! The number was {secret}.")
    print(f"   Your guesses: {guesses}")
    return {"won": False, "attempts": max_attempts, "score": 0,
            "time": elapsed}


def main():
    """Main game controller."""
    display_banner()
    stats = []
    
    while True:
        print("\n📋 MENU:")
        print("  [P] Play a new game")
        print("  [S] View statistics")
        print("  [Q] Quit")
        
        choice = input("\nChoice: ").strip().lower()
        
        if choice == 'p':
            difficulty = get_difficulty()
            print(f"\n🎮 Starting {difficulty.upper()} game...")
            result = play_round(difficulty)
            stats.append(result)
        
        elif choice == 's':
            display_stats(stats)
        
        elif choice == 'q':
            display_stats(stats)
            print("\n👋 Thanks for playing! Goodbye!\n")
            break
        
        else:
            print("❌ Invalid choice.")


# =========================================================
# ENTRY POINT
# =========================================================
if __name__ == "__main__":
    main()
