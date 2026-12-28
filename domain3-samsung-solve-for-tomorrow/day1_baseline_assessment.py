"""Day 1: Baseline Assessment — Programming, Logic & Digital Safety (Samsung SFT).

Run interactively to record your honest baseline score:
    py day1_baseline_assessment.py
"""

from __future__ import annotations

import sys

QUESTIONS = [
    {
        "category": "Programming & Logic",
        "prompt": "Which statement checks an additional condition only if the previous `if` was False?",
        "options": {"A": "else", "B": "elif", "C": "for", "D": "break"},
        "answer": "B",
    },
    {
        "category": "Programming & Logic",
        "prompt": "What does `range(1, 5)` generate in Python?",
        "options": {"A": "1, 2, 3, 4, 5", "B": "0, 1, 2, 3, 4", "C": "1, 2, 3, 4", "D": "2, 3, 4, 5"},
        "answer": "C",
    },
    {
        "category": "Programming & Logic",
        "prompt": "Which Python type stores decimal sensor readings like 27.4?",
        "options": {"A": "int", "B": "float", "C": "bool", "D": "tuple"},
        "answer": "B",
    },
    {
        "category": "Programming & Logic",
        "prompt": "Why should user input be validated before division?",
        "options": {
            "A": "To prevent ZeroDivisionError or invalid types",
            "B": "To make the file larger",
            "C": "Because Git requires it",
            "D": "Python cannot divide floats",
        },
        "answer": "A",
    },
    {
        "category": "Programming & Logic",
        "prompt": "What is the result of `10 > 5 and 3 == 4`?",
        "options": {"A": "True", "B": "False", "C": "None", "D": "10"},
        "answer": "B",
    },
    {
        "category": "Computing & Digital Safety",
        "prompt": "Which practice best protects a student account from unauthorized access?",
        "options": {
            "A": "Reusing the same simple password everywhere",
            "B": "Enabling two-factor authentication (2FA) and using unique strong passwords",
            "C": "Sharing passwords in group chats",
            "D": "Saving passwords inside public GitHub repos",
        },
        "answer": "B",
    },
    {
        "category": "Computing & Digital Safety",
        "prompt": "Which component temporarily holds active programs and data while the computer runs?",
        "options": {"A": "RAM", "B": "Monitor", "C": "USB Cable", "D": "Speaker"},
        "answer": "A",
    },
    {
        "category": "Computing & Digital Safety",
        "prompt": "Which command displays your current working directory in PowerShell / Bash?",
        "options": {"A": "rm", "B": "pwd", "C": "mkdir", "D": "chmod"},
        "answer": "B",
    },
    {
        "category": "Computing & Digital Safety",
        "prompt": "What should you do before plugging an unknown USB drive into a lab PC?",
        "options": {
            "A": "Run every .exe file on it immediately",
            "B": "Do not plug it in; follow lab safety rules and use approved transfer methods",
            "C": "Disable antivirus software",
            "D": "Share it with everyone in the lab",
        },
        "answer": "B",
    },
    {
        "category": "Computing & Digital Safety",
        "prompt": "Why should API keys or secrets never be committed to Git?",
        "options": {
            "A": "Git cannot store text",
            "B": "Committed secrets can be exposed publicly and abused",
            "C": "They break Python loops",
            "D": "They slow down file navigation",
        },
        "answer": "B",
    },
]


def run_quiz() -> None:
    print("=== Samsung Solve for Tomorrow: Baseline Quiz (Logic + Digital Safety) ===")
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
