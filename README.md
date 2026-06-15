# Password Strength Checker 

A Python script that evaluates password strength based on industry-standard security criteria and provides actionable suggestions for improvement.

## Features
- Checks password length (minimum 8 characters)
- Validates presence of uppercase letters
- Validates presence of lowercase letters
- Validates presence of numbers
- Validates presence of special characters
- Provides a strength rating: WEAK, MEDIUM, or STRONG
- Gives specific suggestions to improve weak passwords

## How to Run
```bash
python password_checker.py
```

## Example Output
=== Password Strength Checker ===

Enter your password: abc

Password Strength: WEAK
Suggestions to improve:

→ Use at least 8 characters
→ Add uppercase letters (A-Z)
→ Add numbers (0-9)
→ Add special characters (!@#$...)

## Concepts Used
- Regular expressions (regex)
- Functions and return values
- Conditional logic (if/elif/else)
- Loops
- F-strings

## Author
Sabareesh Valiveti