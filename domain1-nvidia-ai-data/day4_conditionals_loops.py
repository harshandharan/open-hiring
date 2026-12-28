"""Day 4: Five Conditional & Loop Exercises (NVIDIA Domain 1).

Exercises:
1. Number sign & parity classifier (if / elif / else)
2. Student score grade calculator (chained conditionals)
3. Cumulative sum & factorial using a for loop
4. Prime number checker using loop optimization
5. AI data-batch FizzBuzz labeler (loop + compound conditionals)
"""

from __future__ import annotations

import math


def exercise_1_classify_number(n: int) -> str:
    sign = "positive" if n > 0 else ("negative" if n < 0 else "zero")
    parity = "even" if n % 2 == 0 else "odd"
    return f"{n} is {sign} and {parity}"


def exercise_2_grade_score(score: int) -> str:
    if not 0 <= score <= 100:
        return "Invalid score"
    if score >= 90:
        return "A+"
    elif score >= 80:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 60:
        return "C"
    elif score >= 50:
        return "D"
    return "F"


def exercise_3_sum_and_factorial(n: int) -> tuple[int, int]:
    if n < 0:
        raise ValueError("n must be non-negative")
    total = 0
    fact = 1
    for i in range(1, n + 1):
        total += i
        fact *= i
    return total, fact


def exercise_4_is_prime(n: int) -> bool:
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for d in range(3, math.isqrt(n) + 1, 2):
        if n % d == 0:
            return False
    return True


def exercise_5_batch_labels(limit: int) -> list[str]:
    labels: list[str] = []
    for i in range(1, limit + 1):
        if i % 15 == 0:
            labels.append("Train+Eval")
        elif i % 3 == 0:
            labels.append("Train")
        elif i % 5 == 0:
            labels.append("Eval")
        else:
            labels.append(str(i))
    return labels


def run_tests() -> None:
    print("=== Day 4: 5 Conditional & Loop Exercises (NVIDIA Domain 1) ===\n")

    print("[Exercise 1] Sign & Parity Classifier")
    for val in (-7, 0, 14):
        print(f"  {exercise_1_classify_number(val)}")
    assert exercise_1_classify_number(-7) == "-7 is negative and odd"
    assert exercise_1_classify_number(0) == "0 is zero and even"
    assert exercise_1_classify_number(14) == "14 is positive and even"

    print("\n[Exercise 2] Grade Calculator")
    for s in (95, 82, 71, 45, 105):
        print(f"  Score {s} -> {exercise_2_grade_score(s)}")
    assert exercise_2_grade_score(95) == "A+"
    assert exercise_2_grade_score(45) == "F"
    assert exercise_2_grade_score(105) == "Invalid score"

    print("\n[Exercise 3] Cumulative Sum & Factorial")
    total, fact = exercise_3_sum_and_factorial(6)
    print(f"  n=6 -> sum={total}, factorial={fact}")
    assert (total, fact) == (21, 720)
    assert exercise_3_sum_and_factorial(0) == (0, 1)

    print("\n[Exercise 4] Prime Number Checker")
    primes = [k for k in range(1, 30) if exercise_4_is_prime(k)]
    print(f"  Primes below 30: {primes}")
    assert primes == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]

    print("\n[Exercise 5] AI Batch Labeler (1..15)")
    labels = exercise_5_batch_labels(15)
    print("  " + ", ".join(labels))
    assert labels[-1] == "Train+Eval"
    assert labels[2] == "Train"
    assert labels[4] == "Eval"

    print("\nALL 5 EXERCISES PASSED ASSERTION CHECKS.")


if __name__ == "__main__":
    run_tests()
