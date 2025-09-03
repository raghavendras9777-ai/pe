# password_checker.py

def check_password_strength(password):
    score = 0

    # Length check
    if len(password) >= 8:
        score += 2
    elif len(password) >= 5:
        score += 1

    # Contains lowercase
    if any(c.islower() for c in password):
        score += 1
    # Contains uppercase
    if any(c.isupper() for c in password):
        score += 1
    # Contains digit
    if any(c.isdigit() for c in password):
        score += 1
    # Contains special character
    if any(not c.isalnum() for c in password):
        score += 2

    return score

def crack_time_estimate(score):
    # Very simplified crack time estimation
    if score <= 2:
        return "Instantly cracked (<1 second)"
    elif score <= 4:
        return "Seconds to minutes"
    elif score <= 6:
        return "Hours to days"
    else:
        return "Weeks or more"

def main():
    password = input("Enter your password: ")

    # Basic strength check
    score = check_password_strength(password)
    print(f"Password strength score: {score} / 8")

    # Crack time estimation
    time = crack_time_estimate(score)
    print(f"Estimated crack time: {time}")

    # Simple common password check
    # For demo, a small list — ideally use full 'rockyou.txt'
    common_passwords = ["123456", "password", "qwerty", "letmein", "admin"]
    if password.lower() in common_passwords:
        print("Warning: Your password is very common and easy to crack!")

if __name__ == "__main__":
    main()
