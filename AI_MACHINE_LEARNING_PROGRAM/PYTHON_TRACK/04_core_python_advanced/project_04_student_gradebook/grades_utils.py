"""
===========================================================
📦 GRADES UTILITIES MODULE
===========================================================
Reusable functions for the Student Gradebook system.
Demonstrates: module design, comprehensions, dict operations,
             defaultdict, closures, and functional patterns.
===========================================================
"""

from collections import defaultdict


def create_gradebook():
    """Create an empty gradebook data structure."""
    return {}


def add_student(gb, name):
    """Add a student to the gradebook. Returns True if new."""
    if name in gb:
        return False
    gb[name] = {"grades": defaultdict(list)}
    return True


def add_grade(gb, name, subject, grade):
    """Add a grade for a student in a subject."""
    if name not in gb:
        return False
    if not (0 <= grade <= 100):
        return False
    gb[name]["grades"][subject].append(grade)
    return True


def get_student_average(gb, name):
    """Calculate overall average for a student."""
    if name not in gb:
        return 0.0
    grades = gb[name]["grades"]
    all_grades = [g for subj in grades.values() for g in subj]
    return sum(all_grades) / len(all_grades) if all_grades else 0.0


def get_class_stats(gb):
    """Calculate class-wide statistics."""
    if not gb:
        return None
    
    averages = {name: get_student_average(gb, name) for name in gb}
    
    if not averages:
        return None
    
    highest_name = max(averages, key=averages.get)
    lowest_name = min(averages, key=averages.get)
    class_avg = sum(averages.values()) / len(averages)
    
    return {
        "count": len(gb),
        "average": class_avg,
        "highest": {"name": highest_name, "avg": averages[highest_name]},
        "lowest": {"name": lowest_name, "avg": averages[lowest_name]},
    }


def get_honor_roll(gb, threshold=90):
    """Get students with average above threshold, sorted by average."""
    honor = [
        (name, get_student_average(gb, name))
        for name in gb
        if get_student_average(gb, name) >= threshold
    ]
    return sorted(honor, key=lambda x: x[1], reverse=True)


def get_grade_distribution(gb):
    """Count how many students fall into each letter grade."""
    distribution = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}
    
    for name in gb:
        avg = get_student_average(gb, name)
        if avg >= 90:
            distribution["A"] += 1
        elif avg >= 80:
            distribution["B"] += 1
        elif avg >= 70:
            distribution["C"] += 1
        elif avg >= 60:
            distribution["D"] += 1
        else:
            distribution["F"] += 1
    
    return distribution


def search_students(gb, query):
    """Search students by partial name match (case-insensitive)."""
    query_lower = query.lower()
    return [name for name in gb if query_lower in name.lower()]


def get_subject_stats(gb):
    """Get statistics per subject across all students."""
    subject_grades = defaultdict(list)
    
    for name in gb:
        for subject, grades in gb[name]["grades"].items():
            subject_grades[subject].extend(grades)
    
    stats = {}
    for subject, grades in subject_grades.items():
        stats[subject] = {
            "average": sum(grades) / len(grades),
            "highest": max(grades),
            "lowest": min(grades),
            "count": len(grades),
        }
    
    return stats


def export_report(gb):
    """Generate a formatted text report of all data."""
    lines = []
    lines.append("=" * 55)
    lines.append("   📊  GRADEBOOK REPORT")
    lines.append("=" * 55)
    
    stats = get_class_stats(gb)
    if stats:
        lines.append(f"\n  Total Students: {stats['count']}")
        lines.append(f"  Class Average:  {stats['average']:.1f}")
    
    lines.append(f"\n  {'Student':<15} {'Average':>8} {'Grade':>6}")
    lines.append(f"  {'─' * 30}")
    
    for name in sorted(gb.keys()):
        avg = get_student_average(gb, name)
        letter = "A" if avg >= 90 else "B" if avg >= 80 else "C" if avg >= 70 else "D" if avg >= 60 else "F"
        lines.append(f"  {name:<15} {avg:>8.1f} {letter:>6}")
    
    # Subject stats
    subj_stats = get_subject_stats(gb)
    if subj_stats:
        lines.append(f"\n  {'Subject':<15} {'Average':>8} {'High':>6} {'Low':>6}")
        lines.append(f"  {'─' * 36}")
        for subj, s in sorted(subj_stats.items()):
            lines.append(f"  {subj:<15} {s['average']:>8.1f} {s['highest']:>6} {s['lowest']:>6}")
    
    # Honor roll
    honor = get_honor_roll(gb)
    if honor:
        lines.append(f"\n  🏆 Honor Roll:")
        for name, avg in honor:
            lines.append(f"    ⭐ {name}: {avg:.1f}")
    
    lines.append("\n" + "=" * 55)
    return "\n".join(lines)
