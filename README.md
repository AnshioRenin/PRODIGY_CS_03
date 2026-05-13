# Task 03 — Password Complexity Checker

**Prodigy InfoTech | Cybersecurity Internship**

A command-line tool that assesses the strength of a password and gives the user specific, actionable feedback on how to make it stronger.

## How it scores

Each password earns up to **6 points** by passing these checks:

| # | Criterion | Why it matters |
|---|---|---|
| 1 | At least 8 characters | Short passwords fall to brute-force quickly |
| 2 | At least 12 characters (bonus) | Each extra character multiplies cracking time |
| 3 | Contains a lowercase letter | Increases the character space |
| 4 | Contains an uppercase letter | Increases the character space |
| 5 | Contains a digit | Increases the character space |
| 6 | Contains a special character | Maximises the character space |

Two extra rules prevent inflated scores:

- If the password is on the **common-password blocklist** (e.g. `password`, `qwerty123`), the score is capped at **1**.
- If the password is **shorter than 8 characters**, the score is capped at **2** regardless of variety. (A 4-character password with every character class is still trivial to crack.)

| Score | Rating |
|---|---|
| 0–1 | Very Weak |
| 2 | Weak |
| 3 | Moderate |
| 4–5 | Strong |
| 6 | Very Strong |

## Install / run

No third-party libraries needed — just Python 3.

```bash
python3 password_checker.py
```

## Sample run

```
Enter a password to check: P@ssw0rd!
-------------------------------------------------------
  Password length : 9 characters
  Score           : 5 / 6
  Strength rating : Strong

  Criteria:
    [✓] At least 8 characters
    [✗] At least 12 characters (bonus)
    [✓] Contains lowercase letter (a-z)
    [✓] Contains uppercase letter (A-Z)
    [✓] Contains digit (0-9)
    [✓] Contains special character (!@#$ ...)

  Feedback:
    - Lengthening it to 12+ characters will make it noticeably stronger.
-------------------------------------------------------
```

Type `quit` as the password to exit. The tool uses `getpass` so the password isn't echoed to the terminal.

## Implementation notes

- `check_password(password)` is the core function. It returns a dict with `score`, `rating`, per-check booleans, and human-readable feedback — easy to plug into a web form or GUI later.
- `render_report()` is the presentation layer, kept separate so the logic is testable.
- The blocklist is a small built-in set. In production you'd integrate with a real breach corpus such as the [HaveIBeenPwned k-anonymity API](https://haveibeenpwned.com/API/v3#PwnedPasswords).

## Files

| File | Purpose |
|---|---|
| `password_checker.py` | The program |
| `README.md` | This documentation |
