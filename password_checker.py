import re
def check_password_strength(password):
    score = 0
    feedback = []
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters")
        
    if re.search(r'[A-Z]', password):
        score += 1
    else:
        feedback.append("Add uppercase letters (A-Z)")
        
    if re.search(r'[a-z]', password):
        score += 1
    else:
        feedback.append("Add lowercase letters (a-z)")
                
    if re.search(r'[0-9]', password):
        score += 1
    else:
        feedback.append("Add numbers (0-9)")
        
    if re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        score += 1
    else:
        feedback.append("Add special characters (!@#$...)")
    if score <= 2:
        strength = "WEAK"
    elif score == 3 or score == 4:
        strength = "MEDIUM"
    else:
        strength = "STRONG"
        
    return strength, feedback

print("=== Password Strength Checker ===")
password = input("Enter your password: ")
strength, feedback = check_password_strength(password)

print(f"\nPassword Strength: {strength}")

if feedback:
    print("\nSuggestions to improve:")
    for tip in feedback:
        print(f"  → {tip}")
else:
    print("\nYour password is perfect!")