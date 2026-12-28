"""Day 1: Baseline Assessment — Python, Logic & Data Literacy (NVIDIA Domain 1).

Run interactively to record your honest baseline score:
    py day1_baseline_assessment.py

Preview questions without taking input:
    py day1_baseline_assessment.py --list
"""

from __future__ import annotations

import sys

QUESTIONS = [
    {
        "category": "Python Basics",
        "prompt": "What is the output of: type(3 / 2) in Python 3?",
        "options": {"A": "<class 'int'>", "B": "<class 'float'>", "C": "<class 'str'>", "D": "<class 'bool'>"},
        "answer": "B",
    },
    {
        "category": "Python Basics",
        "prompt": "Which data type is immutable in Python?",
        "options": {"A": "list", "B": "dict", "C": "set", "D": "tuple"},
        "answer": "D",
    },
    {
        "category": "Python Basics",
        "prompt": "What does 'nvidia'[1:4] return?",
        "options": {"A": "'nvi'", "B": "'vid'", "C": "'idi'", "D": "'via'"},
        "answer": "B",
    },
    {
        "category": "Python Basics",
        "prompt": "Which keyword is used to convert user input '42' into an integer?",
        "options": {"A": "str()", "B": "float()", "C": "int()", "D": "bool()"},
        "answer": "C",
    },
    {
        "category": "Logic & Control Flow",
        "prompt": "How many times does `for i in range(2, 10, 2):` execute?",
        "options": {"A": "3", "B": "4", "C": "5", "D": "8"},
        "answer": "B",
    },
    {
        "category": "Logic & Control Flow",
        "prompt": "What is the value of: (True and False) or (not False)?",
        "options": {"A": "True", "B": "False", "C": "None", "D": "TypeError"},
        "answer": "A",
    },
    {
        "category": "Logic & Control Flow",
        "prompt": "Which loop statement immediately skips the rest of the current iteration?",
        "options": {"A": "break", "B": "pass", "C": "continue", "D": "return"},
        "answer": "C",
    },
    {
        "category": "Data Literacy",
        "prompt": "Which measure of central tendency is least affected by extreme outliers?",
        "options": {"A": "Mean", "B": "Median", "C": "Range", "D": "Sum"},
        "answer": "B",
    },
    {
        "category": "Data Literacy",
        "prompt": "In a CSV dataset, what does each row typically represent?",
        "options": {"A": "A column header only", "B": "A single record/observation", "C": "A Python package", "D": "A chart axis"},
        "answer": "B",
    },
    {
        "category": "Data Literacy",
        "prompt": "Before training an ML model, why should you inspect missing and duplicate values?",
        "options": {
            "A": "To slow down the GPU",
            "B": "To ensure data quality and avoid biased or broken results",
            "C": "To convert code to HTML",
            "D": "Because Python forbids floats",
        },
        "answer": "B",
    },
]


def list_questions() -> None:
    print("=== Domain 1 (NVIDIA) Baseline Assessment Preview (10 Questions) ===")
    for idx, q in enumerate(QUESTIONS, start=1):
        print(f"\nQ{idx} [{q['category']}]: {q['prompt']}")
        for key, value in q["options"].items():
            print(f"   {key}) {value}")


def run_quiz() -> None:
    print("=== Domain 1 (NVIDIA): Python, Logic & Data Literacy Baseline Quiz ===")
    print("Answer honestly (A/B/C/D). Record your final score in baseline_results.md.\n")
    score = 0
    by_category: dict[str, list[int]] = {}

    for idx, q in enumerate(QUESTIONS, start=1):
        print(f"Q{idx} [{q['category']}]: {q['prompt']}")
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
            print("  -> Correct!\n")
        else:
            print(f"  -> Incorrect (correct answer: {q['answer']})\n")

        cat_stats = by_category.setdefault(q["category"], [0, 0])
        cat_stats[1] += 1
        if correct:
            cat_stats[0] += 1

    print("=== Final Baseline Score ===")
    for cat, (got, total) in by_category.items():
        print(f"  {cat}: {got}/{total}")
    pct = (score / len(QUESTIONS)) * 100
    print(f"  TOTAL: {score}/{len(QUESTIONS)} ({pct:.0f}%)")


if __name__ == "__main__":
    if "--list" in sys.argv:
        list_questions()
    else:
        run_quiz()
