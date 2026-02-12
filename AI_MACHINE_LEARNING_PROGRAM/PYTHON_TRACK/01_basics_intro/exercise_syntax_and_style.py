"""
===========================================================
✏️  EXERCISE 1.3: PEP 8 REFACTORING CHALLENGE
===========================================================
Week 1 | Lesson: syntax_and_style.py
Difficulty: ⭐⭐ (Beginner+)
Estimated Time: 30-40 minutes
===========================================================

📋 INSTRUCTIONS:
    Below is BADLY FORMATTED Python code that works but
    violates PEP 8 in many ways. Your job is to:

    1. Identify ALL style violations
    2. Rewrite the code following PEP 8 guidelines
    3. Add proper comments and docstrings
    4. Keep the SAME functionality — output must not change!

📌 RULES:
    - Do NOT change what the code does
    - Fix ALL naming, spacing, and formatting issues
    - Add docstrings to every function
    - Add meaningful comments where helpful
===========================================================
"""

# ─────────────────────────────────────────────────────────
# TASK 1: Fix this badly formatted code
# ─────────────────────────────────────────────────────────
# Below is the UGLY version. Rewrite it properly below.
#
# UGLY CODE (DO NOT RUN — just read and fix):
"""
import math,sys,os
x=10;y=20;z=30
def CalculateArea(Length,Width):
 area=Length*Width
 if area>100:
  print("large area")
 elif area>50:
  print( "medium area" )
 else:
  print("small area")
 return area
def convertTemp(f):
 c=(f-32)*5/9
 return c
class student_record:
 def __init__(self,Name,AGE,gpa):
  self.Name=Name;self.AGE=AGE;self.gpa=gpa
 def Display(self):
  print(self.Name+" is "+str(self.AGE)+" years old with GPA: "+str(self.gpa))
 def isPassing(self):
  if self.gpa>=2.0:
   return True
  else:
   return False
myArea=CalculateArea(15,8)
print("Area: "+str(myArea))
temp=convertTemp(98.6)
print("Temp: "+str(temp))
s1=student_record("Alice",20,3.5)
s2=student_record("Bob",22,1.8)
s1.Display()
s2.Display()
print("Alice passing: "+str(s1.isPassing()))
print("Bob passing: "+str(s2.isPassing()))
"""

# ─────────────────────────────────────────────────────────
# YOUR PEP 8 COMPLIANT VERSION BELOW:
# ─────────────────────────────────────────────────────────

# YOUR CODE HERE — rewrite the entire ugly code block above
# following all PEP 8 rules. Expected output should be identical.


# ─────────────────────────────────────────────────────────
# TASK 2: Identify the violations
# ─────────────────────────────────────────────────────────
# List ALL PEP 8 violations you found in the ugly code.
# Write them as comments below.

# VIOLATION 1: ...
# VIOLATION 2: ...
# VIOLATION 3: ...
# (continue listing all violations you found)


# ─────────────────────────────────────────────────────────
# TASK 3: Write a NEW function following perfect PEP 8
# ─────────────────────────────────────────────────────────
# Write a function called 'calculate_bmi' that:
# - Takes weight_kg (float) and height_m (float) as parameters
# - Returns the BMI value (float)
# - Has a proper docstring with Args, Returns, and Example
# - Prints the BMI category:
#     < 18.5  → Underweight
#     18.5-24.9 → Normal
#     25-29.9 → Overweight
#     >= 30   → Obese
# - Uses proper naming, spacing, and formatting

# YOUR CODE HERE


# ─────────────────────────────────────────────────────────
# 🧪 TEST YOURSELF:
# ─────────────────────────────────────────────────────────
"""
Verification Checklist:
  □ All variables use snake_case
  □ All functions use snake_case
  □ Class uses PascalCase
  □ Constants use UPPER_SNAKE_CASE
  □ 4-space indentation everywhere
  □ Spaces around all operators
  □ Every function has a docstring
  □ No line exceeds 79 characters
  □ Output matches the ugly version exactly
  □ Code passes: python -m py_compile exercise_syntax_and_style.py

BONUS: Install and run these tools on your file:
  pip install black flake8
  black exercise_syntax_and_style.py
  flake8 exercise_syntax_and_style.py
"""

# ─────────────────────────────────────────────────────────
# 📤 SUBMISSION:
# ─────────────────────────────────────────────────────────
"""
1. Save as: exercise_syntax_and_style_YOURNAME.py
2. Ensure flake8 reports 0 errors
3. Push to GitHub and submit the link
"""
