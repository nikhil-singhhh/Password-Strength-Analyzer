import string
import math

COMMON_PASSWORDS = [
    '123456', 'password', '123456789', '12345678', '12345', 'qwerty',
    'admin', 'welcome', 'abc123', 'letmein', 'password1', 'monkey',
]

def calculate_entropy(password: str) -> float:
    charset = 0
    if any(c.islower() for c in password):
        charset += 26
    if any(c.isupper() for c in password):
        charset += 26
    if any(c.isdigit() for c in password):
        charset += 10
    if any(c in string.punctuation for c in password):
        charset += len(string.punctuation)
    if any(c.isspace() for c in password):
        charset += 1  # Space character

    if charset == 0:
        return 0

    entropy = len(password) * math.log2(charset)
    return round(entropy, 2)


def get_verdict(score: int) -> str:
    if score < 40:
        return "Weak"
    if score < 60:
        return "Moderate"
    if score < 80:
        return "Strong"
    return "Very Strong"

def score_password(password: str) -> dict:
    scorer = 0
    length = len(password)
    entropy = calculate_entropy(password)

    if length >= 8:
        scorer += 20
    if length >= 12:
        scorer += 10
    if any(c.isupper() for c in password):
        scorer += 10
    if any(c.islower() for c in password):
        scorer += 10
    if any(c.isdigit() for c in password):
        scorer += 10
    if any(c in string.punctuation for c in password):
        scorer += 10
    if entropy >= 50:
        scorer += 20

    if password.lower() in COMMON_PASSWORDS:
        scorer = max(0, scorer - 40)

    score = min(scorer, 100)
    strength = get_verdict(score)

    return {
        "length": length,
        "entropy": entropy,
        "score": score,
        "verdict": strength,
        "strength": strength
    }

def main():
    print("Password Strength Checker")
    password = input("Enter a password to check : ")

    result = score_password(password)
    print("\n--- password Analysis ---")
    print(f"Length:   {result['length']}")
    print(f"Entropy:   {result['entropy']} bits")
    print(f"Score:   {result['score']} / 100")
    print(f"Verdict:   {result['verdict']}")

if __name__ == "__main__":
    main()