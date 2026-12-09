import getpass
import string

COMMON_PASSWORDS = {
    "password",
    "password123",
    "123456",
    "12345678",
    "qwerty",
    "admin",
    "welcome"
}


def check_password(password):

    score = 0
    advice = []

    # Check length
    if len(password) >= 12:
        score += 1
    else:
        advice.append("Use at least 12 characters.")

    # Check lowercase
    if any(c.islower() for c in password):
        score += 1
    else:
        advice.append("Add lowercase letters.")

    # Check uppercase
    if any(c.isupper() for c in password):
        score += 1
    else:
        advice.append("Add uppercase letters.")

    # Check digits
    if any(c.isdigit() for c in password):
        score += 1
    else:
        advice.append("Add numbers.")

    # Check special characters
    if any(c in string.punctuation for c in password):
        score += 1
    else:
        advice.append("Add special characters.")

    # Check common passwords
    if password.lower() not in COMMON_PASSWORDS:
        score += 1
    else:
        advice.append("Avoid common passwords.")

    # Check repeated characters
    repeated = any(
        password[i] == password[i + 1] ==
        password[i + 2] == password[i + 3]
        for i in range(len(password) - 3)
    )

    if not repeated:
        score += 1
    else:
        advice.append("Avoid repeating the same character 4 or more times.")

    # Final result
    if score >= 6:
        strength = "Strong"
    elif score >= 4:
        strength = "Medium"
    else:
        strength = "Weak"

    return strength, score, advice


def main():

    print("===== PASSWORD STRENGTH CHECKER =====")

    password = getpass.getpass("Enter your password: ")

    strength, score, advice = check_password(password)

    print("\nPassword Strength:", strength)
    print("Score:", score, "/ 7")

    if advice:
        print("\nSuggestions:")
        for item in advice:
            print("-", item)
    else:
        print("\nGreat! Your password meets all checks.")


if __name__ == "__main__":
    main()