"""
Task-03 : Password Complexity Checker
Prodigy InfoTech Cybersecurity Internship

Assesses the strength of a password based on:
  - length
  - presence of lowercase letters
  - presence of uppercase letters
  - presence of digits
  - presence of special characters
  - absence from a small list of very common passwords

Returns a strength rating (Very Weak / Weak / Moderate / Strong / Very Strong)
and friendly, specific feedback on how to improve.
"""

import string
import getpass


# A tiny built-in blocklist. In a real product you'd use a large breach
# corpus (e.g. HaveIBeenPwned's k-anonymity API or rockyou.txt).
COMMON_PASSWORDS = {
    "password", "password1", "password123", "123456", "12345678",
    "123456789", "qwerty", "qwerty123", "abc123", "letmein",
    "welcome", "admin", "iloveyou", "monkey", "111111", "dragon",
    "sunshine", "princess", "football", "00000000",
}

SPECIAL_CHARS = set(string.punctuation)  # !"#$%&'()*+,-./:;<=>?@[\]^_`{|}~


def check_password(password: str) -> dict:
    """
    Score a password out of 6 and return a detailed report.

    Returns a dict with:
        score    : int (0-6)
        rating   : str  (Very Weak / Weak / Moderate / Strong / Very Strong)
        checks   : dict of bool — which criteria passed
        feedback : list of str — what to fix
    """
    checks = {
        "length_8":       len(password) >= 8,
        "length_12":      len(password) >= 12,
        "has_lowercase":  any(c.islower() for c in password),
        "has_uppercase":  any(c.isupper() for c in password),
        "has_digit":      any(c.isdigit() for c in password),
        "has_special":    any(c in SPECIAL_CHARS for c in password),
    }

    is_common = password.lower() in COMMON_PASSWORDS

    score = sum(checks.values())
    if is_common:
        # Even an otherwise complex string is useless if it's well known.
        score = min(score, 1)
    if not checks["length_8"]:
        # Short passwords get cracked fast regardless of character variety.
        # Cap the score so a 4-character "aB3$" can't be called Strong.
        score = min(score, 2)

    # Build human-readable feedback.
    feedback = []
    if is_common:
        feedback.append("This password is on a well-known common-password list. Pick something unique.")
    if not checks["length_8"]:
        feedback.append("Use at least 8 characters (12+ is much better).")
    elif not checks["length_12"]:
        feedback.append("Lengthening it to 12+ characters will make it noticeably stronger.")
    if not checks["has_lowercase"]:
        feedback.append("Add lowercase letters (a-z).")
    if not checks["has_uppercase"]:
        feedback.append("Add uppercase letters (A-Z).")
    if not checks["has_digit"]:
        feedback.append("Add digits (0-9).")
    if not checks["has_special"]:
        feedback.append("Add a special character (e.g. ! @ # $ % &).")

    if not feedback:
        feedback.append("Excellent — meets every criterion. Don't reuse it across sites!")

    rating = {
        0: "Very Weak",
        1: "Very Weak",
        2: "Weak",
        3: "Moderate",
        4: "Strong",
        5: "Strong",
        6: "Very Strong",
    }[score]

    return {
        "score": score,
        "rating": rating,
        "checks": checks,
        "feedback": feedback,
        "is_common": is_common,
    }


def render_report(password: str, report: dict) -> str:
    """Return a printable, multi-line report for the user."""
    lines = []
    lines.append("-" * 55)
    lines.append(f"  Password length : {len(password)} characters")
    lines.append(f"  Score           : {report['score']} / 6")
    lines.append(f"  Strength rating : {report['rating']}")
    lines.append("")
    lines.append("  Criteria:")
    icons = {True: "[✓]", False: "[✗]"}
    pretty = {
        "length_8":      "At least 8 characters",
        "length_12":     "At least 12 characters (bonus)",
        "has_lowercase": "Contains lowercase letter (a-z)",
        "has_uppercase": "Contains uppercase letter (A-Z)",
        "has_digit":     "Contains digit (0-9)",
        "has_special":   "Contains special character (!@#$ ...)",
    }
    for key, label in pretty.items():
        lines.append(f"    {icons[report['checks'][key]]} {label}")
    lines.append("")
    lines.append("  Feedback:")
    for tip in report["feedback"]:
        lines.append(f"    - {tip}")
    lines.append("-" * 55)
    return "\n".join(lines)


def main() -> None:
    print("=" * 55)
    print("       PASSWORD COMPLEXITY CHECKER")
    print("         Prodigy InfoTech - Task 03")
    print("=" * 55)
    print("Type 'quit' as the password to exit.\n")

    while True:
        # getpass hides the password from the terminal as you type.
        # If the terminal doesn't support hiding it falls back to plain input.
        try:
            pwd = getpass.getpass("Enter a password to check: ")
        except Exception:
            pwd = input("Enter a password to check: ")

        if pwd.lower() == "quit":
            print("Goodbye!")
            break
        if not pwd:
            print("  ! Empty password. Try again.\n")
            continue

        report = check_password(pwd)
        print(render_report(pwd, report))
        print()


if __name__ == "__main__":
    main()
