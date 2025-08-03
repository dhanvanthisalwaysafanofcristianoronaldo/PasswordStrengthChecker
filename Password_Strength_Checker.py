import re

def check_strength(password):
    suggestions = []
    score = 0

    # Check length
    if len(password) < 8:
        suggestions.append("Use at least 8 characters.")
    else:
        score += 1

    # Check for uppercase
    if not re.search(r"[A-Z]", password):
        suggestions.append("Include at least one uppercase letter.")
    else:
        score += 1

    # Check for lowercase
    if not re.search(r"[a-z]", password):
        suggestions.append("Include at least one lowercase letter.")
    else:
        score += 1

    # Check for digit
    if not re.search(r"\d", password):
        suggestions.append("Include at least one number.")
    else:
        score += 1

    # Check for symbol
    if not re.search(r"[^A-Za-z0-9]", password):
        suggestions.append("Include at least one symbol (e.g., !, @, #, etc.).")
    else:
        score += 1

    # Strength rating
    if score <= 2:
        strength = "Weak"
    elif score == 3 or score == 4:
        strength = "Moderate"
    else:
        strength = "Strong"

    return strength, suggestions

def main():
    print("=== Password Strength Checker ===")
    password = input("Enter your password: ")
    strength, suggestions = check_strength(password)
    print(f"\nStrength: {strength}")
    if suggestions:
        print("Suggestions to improve security:")
        for s in suggestions:
            print(f"- {s}")

if __name__ == "__main__":
    main()
