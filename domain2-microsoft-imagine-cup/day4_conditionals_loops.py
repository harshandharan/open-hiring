"""Day 4: Five Conditional & Loop Exercises (Microsoft Imagine Cup, Domain 2).

Exercises:
1. Leap year validator (compound conditionals)
2. Cloud usage tier classifier (if / elif / else)
3. Retry / validation loop simulator (while loop with max attempts)
4. Fibonacci sequence generator (for loop)
5. Password strength evaluator (loop + boolean flags)
"""

from __future__ import annotations


def exercise_1_is_leap_year(year: int) -> bool:
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)


def exercise_2_cloud_tier(requests_per_day: int) -> str:
    if requests_per_day < 0:
        return "Invalid"
    if requests_per_day <= 1_000:
        return "Free Tier"
    elif requests_per_day <= 50_000:
        return "Standard Tier"
    elif requests_per_day <= 500_000:
        return "Pro Tier"
    return "Enterprise Tier"


def exercise_3_simulate_pin_attempts(correct_pin: str, attempts: list[str], max_tries: int = 3) -> str:
    idx = 0
    while idx < len(attempts) and idx < max_tries:
        if attempts[idx] == correct_pin:
            return f"Access granted on attempt {idx + 1}"
        idx += 1
    return f"Account locked after {min(len(attempts), max_tries)} failed attempts"


def exercise_4_fibonacci(count: int) -> list[int]:
    if count <= 0:
        return []
    seq = [0]
    if count == 1:
        return seq
    seq.append(1)
    for _ in range(2, count):
        seq.append(seq[-1] + seq[-2])
    return seq


def exercise_5_password_strength(pw: str) -> str:
    has_upper = False
    has_lower = False
    has_digit = False
    has_symbol = False
    for ch in pw:
        if ch.isupper():
            has_upper = True
        elif ch.islower():
            has_lower = True
        elif ch.isdigit():
            has_digit = True
        else:
            has_symbol = True
    score = sum((len(pw) >= 8, has_upper, has_lower, has_digit, has_symbol))
    if score >= 5:
        return "Strong"
    elif score >= 3:
        return "Moderate"
    return "Weak"


def run_tests() -> None:
    print("=== Day 4: 5 Conditional & Loop Exercises (Microsoft Imagine Cup) ===\n")

    print("[Exercise 1] Leap Year Validator")
    for yr in (1900, 2000, 2024, 2026):
        print(f"  {yr}: {exercise_1_is_leap_year(yr)}")
    assert exercise_1_is_leap_year(1900) is False
    assert exercise_1_is_leap_year(2000) is True
    assert exercise_1_is_leap_year(2024) is True
    assert exercise_1_is_leap_year(2026) is False

    print("\n[Exercise 2] Cloud Usage Tier Classifier")
    for req in (500, 12000, 250000, 1000000):
        print(f"  {req:>9} req/day -> {exercise_2_cloud_tier(req)}")
    assert exercise_2_cloud_tier(500) == "Free Tier"
    assert exercise_2_cloud_tier(1000000) == "Enterprise Tier"

    print("\n[Exercise 3] PIN Retry Limiter (while loop)")
    r1 = exercise_3_simulate_pin_attempts("2468", ["1111", "2468", "9999"])
    r2 = exercise_3_simulate_pin_attempts("2468", ["1111", "2222", "3333"])
    print(f"  Case 1: {r1}")
    print(f"  Case 2: {r2}")
    assert r1 == "Access granted on attempt 2"
    assert r2 == "Account locked after 3 failed attempts"

    print("\n[Exercise 4] Fibonacci Sequence (8 terms)")
    fib = exercise_4_fibonacci(8)
    print(f"  {fib}")
    assert fib == [0, 1, 1, 2, 3, 5, 8, 13]

    print("\n[Exercise 5] Password Strength Checker")
    for sample in ("abc", "Hello123", "Safe@2026"):
        print(f"  '{sample}' -> {exercise_5_password_strength(sample)}")
    assert exercise_5_password_strength("abc") == "Weak"
    assert exercise_5_password_strength("Hello123") == "Moderate"
    assert exercise_5_password_strength("Safe@2026") == "Strong"

    print("\nALL 5 EXERCISES PASSED ASSERTION CHECKS.")


if __name__ == "__main__":
    run_tests()
