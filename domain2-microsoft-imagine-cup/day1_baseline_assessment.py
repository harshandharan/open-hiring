"""Day 1: Baseline Assessment — Programming & Logic (Microsoft Imagine Cup, Domain 2).

Run interactively to record your honest baseline score:
    py day1_baseline_assessment.py
"""

from __future__ import annotations

import sys

QUESTIONS = [
    {
        "category": "Programming Fundamentals",
        "prompt": "What is the purpose of a variable in a program?",
        "options": {
            "A": "To permanently lock the CPU",
            "B": "To store and reference data values in memory",
            "C": "To replace the operating system",
            "D": "To create Git branches",
        },
        "answer": "B",
    },
    {
        "category": "Programming Fundamentals",
        "prompt": "Which operator checks equality (value comparison) in Python?",
        "options": {"A": "=", "B": "==", "C": ":=", "D": "=>"},
        "answer": "B",
    },
    {
        "category": "Programming Fundamentals",
        "prompt": "What happens if you try to add '10' + 5 in Python without conversion?",
        "options": {"A": "15", "B": "'105'", "C": "TypeError", "D": "SyntaxError"},
        "answer": "C",
    },
    {
        "category": "Programming Fundamentals",
        "prompt": "Which data type is best suited to represent whether a feature flag is enabled?",
        "options": {"A": "float", "B": "bool", "C": "str", "D": "int"},
        "answer": "B",
    },
    {
        "category": "Control Flow & Logic",
        "prompt": "A year divisible by 400 is:",
        "options": {"A": "Never a leap year", "B": "Always a leap year", "C": "Only leap in February 30", "D": "Undefined"},
        "answer": "B",
    },
    {
        "category": "Control Flow & Logic",
        "prompt": "When should you prefer a `while` loop over a `for` loop?",
        "options": {
            "A": "When the number of iterations depends on a runtime condition",
            "B": "Only when printing strings",
            "C": "When iterating over a fixed list of 5 items",
            "D": "While loops cannot use conditions",
        },
        "answer": "A",
    },
    {
        "category": "Control Flow & Logic",
        "prompt": "What is the output of `17 % 5`?",
        "options": {"A": "3", "B": "2", "C": "3.4", "D": "5"},
        "answer": "B",
    },
    {
        "category": "Software & Git Basics",
        "prompt": "Which Git command stages all modified files for the next commit?",
        "options": {"A": "git push", "B": "git add .", "C": "git init", "D": "git clone"},
        "answer": "B",
    },
    {
        "category": "Software & Git Basics",
        "prompt": "What file in a Git repository prevents temporary/secret files from being committed?",
        "options": {"A": "README.md", "B": ".gitignore", "C": "index.html", "D": "main.py"},
        "answer": "B",
    },
    {
        "category": "Software & Git Basics",
        "prompt": "Why do software teams write a README.md in every project repository?",
        "options": {
            "A": "To compile Python into binary",
            "B": "To document purpose, setup, and usage clearly",
            "C": "To hide source code from collaborators",
            "D": "To replace unit tests",
        },
        "answer": "B",
    },
]


def run_quiz() -> None:
    print("=== Domain 2 (Microsoft Imagine Cup): Programming & Logic Baseline Quiz ===")
    score = 0
    by_category: dict[str, list[int]] = {}
    for idx, q in enumerate(QUESTIONS, start=1):
        print(f"\nQ{idx} [{q['category']}]: {q['prompt']}")
        for key, value in q["options"].items():
            print(f"   {key}) {value}")
        while True:
            ans = input("Your answer (A/B/C/D): ").strip().upper()
            if ans in q["options"]:
                break
            print("Please enter A, B, C, or D.")
        correct = ans == q["answer"]
        if correct:
            score += 1
            print("  -> Correct!")
        else:
            print(f"  -> Incorrect (correct answer: {q['answer']})")
        stats = by_category.setdefault(q["category"], [0, 0])
        stats[1] += 1
        if correct:
            stats[0] += 1

    print("\n=== Final Baseline Score ===")
    for cat, (got, total) in by_category.items():
        print(f"  {cat}: {got}/{total}")
    print(f"  TOTAL: {score}/{len(QUESTIONS)} ({score / len(QUESTIONS) * 100:.0f}%)")


if __name__ == "__main__":
    if "--list" in sys.argv:
        for i, q in enumerate(QUESTIONS, 1):
            print(f"Q{i} [{q['category']}]: {q['prompt']}")
    else:
        run_quiz()
