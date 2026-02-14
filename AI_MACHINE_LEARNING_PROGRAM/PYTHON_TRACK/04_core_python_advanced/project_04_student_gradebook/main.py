"""
===========================================================
🎓 PROJECT 4: STUDENT GRADEBOOK SYSTEM
===========================================================
A comprehensive gradebook using advanced Python features:
  - Closures and factory functions
  - Decorators for logging and validation
  - Dict/set operations for data management
  - List comprehensions for data processing
  - Modules for code organization
===========================================================
"""

from grades_utils import (
    create_gradebook, add_student, add_grade,
    get_student_average, get_class_stats,
    get_honor_roll, get_grade_distribution,
    search_students, export_report
)
from functools import wraps


# =========================================================
# DECORATORS
# =========================================================
def log_action(func):
    """Log all gradebook actions."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(f"  [LOG] {func.__name__} executed")
        return result
    return wrapper


def require_confirmation(func):
    """Ask for confirmation before destructive actions."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        response = input(f"  Confirm {func.__name__}? (y/n): ").strip().lower()
        if response == 'y':
            return func(*args, **kwargs)
        print("  Action cancelled.")
        return None
    return wrapper


# =========================================================
# DISPLAY FUNCTIONS
# =========================================================
def display_banner():
    print("\n" + "=" * 55)
    print("   🎓  STUDENT GRADEBOOK SYSTEM  🎓")
    print("=" * 55)


def display_menu():
    print("\n📋 MENU:")
    print("  [1] Add Student")
    print("  [2] Add Grade")
    print("  [3] View Student Report")
    print("  [4] View Class Statistics")
    print("  [5] Honor Roll")
    print("  [6] Grade Distribution")
    print("  [7] Search Students")
    print("  [8] Export Full Report")
    print("  [9] Load Sample Data")
    print("  [0] Exit")
    return input("\nChoice: ").strip()


def display_student_report(gb, name):
    """Display detailed report for a student."""
    if name not in gb:
        print(f"  ❌ Student '{name}' not found.")
        return
    
    student = gb[name]
    avg = get_student_average(gb, name)
    
    print(f"\n  📊 Report Card: {name}")
    print(f"  {'─' * 40}")
    
    for subject, grades in student["grades"].items():
        subj_avg = sum(grades) / len(grades) if grades else 0
        print(f"  {subject:15s} | Grades: {grades} | Avg: {subj_avg:.1f}")
    
    print(f"  {'─' * 40}")
    print(f"  {'Overall Average':15s} | {avg:.1f}")
    
    # Letter grade
    if avg >= 90: letter = "A"
    elif avg >= 80: letter = "B"
    elif avg >= 70: letter = "C"
    elif avg >= 60: letter = "D"
    else: letter = "F"
    print(f"  {'Letter Grade':15s} | {letter}")


def load_sample_data(gb):
    """Load sample data for testing."""
    samples = {
        "Alice": {"Math": [95, 88, 92], "Science": [90, 85, 93], "English": [88, 92, 90]},
        "Bob": {"Math": [72, 68, 75], "Science": [80, 78, 82], "English": [65, 70, 68]},
        "Charlie": {"Math": [88, 92, 85], "Science": [95, 90, 88], "English": [82, 80, 85]},
        "Diana": {"Math": [60, 55, 62], "Science": [58, 65, 60], "English": [70, 72, 68]},
        "Eve": {"Math": [98, 95, 97], "Science": [100, 95, 98], "English": [92, 95, 90]},
        "Frank": {"Math": [78, 82, 80], "Science": [75, 70, 72], "English": [85, 88, 82]},
    }
    
    for name, subjects in samples.items():
        add_student(gb, name)
        for subject, grades in subjects.items():
            for grade in grades:
                add_grade(gb, name, subject, grade)
    
    print(f"  ✅ Loaded {len(samples)} students with sample data.")


# =========================================================
# MAIN APPLICATION
# =========================================================
def main():
    display_banner()
    gb = create_gradebook()
    
    while True:
        choice = display_menu()
        
        if choice == "1":
            name = input("  Student name: ").strip()
            if name:
                result = add_student(gb, name)
                print(f"  {'✅' if result else '⚠️ Already exists'}: {name}")
        
        elif choice == "2":
            name = input("  Student name: ").strip()
            subject = input("  Subject: ").strip()
            try:
                grade = float(input("  Grade (0-100): ").strip())
                result = add_grade(gb, name, subject, grade)
                if result:
                    print(f"  ✅ Added {grade} for {name} in {subject}")
                else:
                    print(f"  ❌ Student '{name}' not found.")
            except ValueError:
                print("  ❌ Invalid grade. Enter a number.")
        
        elif choice == "3":
            name = input("  Student name: ").strip()
            display_student_report(gb, name)
        
        elif choice == "4":
            stats = get_class_stats(gb)
            if stats:
                print("\n  📊 Class Statistics:")
                print(f"  {'─' * 40}")
                print(f"  Students: {stats['count']}")
                print(f"  Class Average: {stats['average']:.1f}")
                print(f"  Highest: {stats['highest']['name']} ({stats['highest']['avg']:.1f})")
                print(f"  Lowest: {stats['lowest']['name']} ({stats['lowest']['avg']:.1f})")
            else:
                print("  No students in gradebook.")
        
        elif choice == "5":
            threshold = input("  GPA threshold (default 90): ").strip()
            threshold = float(threshold) if threshold else 90
            honor = get_honor_roll(gb, threshold)
            print(f"\n  🏆 Honor Roll (≥{threshold}):")
            if honor:
                for name, avg in honor:
                    print(f"    ⭐ {name}: {avg:.1f}")
            else:
                print("    No students qualify.")
        
        elif choice == "6":
            dist = get_grade_distribution(gb)
            if dist:
                print("\n  📊 Grade Distribution:")
                for letter, count in sorted(dist.items()):
                    bar = "█" * count
                    print(f"    {letter}: {bar} ({count})")
        
        elif choice == "7":
            query = input("  Search query: ").strip()
            results = search_students(gb, query)
            print(f"\n  🔍 Results for '{query}':")
            for name in results:
                avg = get_student_average(gb, name)
                print(f"    {name}: {avg:.1f}")
        
        elif choice == "8":
            report = export_report(gb)
            print(f"\n{report}")
        
        elif choice == "9":
            load_sample_data(gb)
        
        elif choice == "0":
            print("\n  👋 Goodbye!\n")
            break
        
        else:
            print("  ❌ Invalid choice.")


if __name__ == "__main__":
    main()
