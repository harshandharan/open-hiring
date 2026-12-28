"""Day 3: Variables, Data Types & Input/Output (Microsoft Imagine Cup, Domain 2).

Interactive/demo Imagine Cup project pitch intake & cloud cost estimator.
"""

from __future__ import annotations

import sys


def build_project_profile(
    title: str,
    team_size: int,
    target_users: int,
    cost_per_1k_users_usd: float,
    uses_cloud_ai: bool,
) -> dict[str, object]:
    monthly_est = (target_users / 1000.0) * cost_per_1k_users_usd
    if uses_cloud_ai:
        monthly_est *= 1.35
    return {
        "title": title,
        "team_size": team_size,
        "target_users": target_users,
        "uses_cloud_ai": uses_cloud_ai,
        "monthly_est_usd": round(monthly_est, 2),
        "annual_est_usd": round(monthly_est * 12, 2),
    }


def main() -> None:
    print("=== Day 3: Imagine Cup Project Intake (Variables, Types & I/O) ===")
    if "--demo" in sys.argv:
        print("Mode: Non-interactive demo with sample inputs")
        title = "CampusAssist Cloud"
        team_size = 4
        target_users = 2500
        cost_per_1k = 12.50
        uses_ai = True
    else:
        title = input("Project title: ").strip() or "Untitled Idea"
        team_size = int(input("Team size (1-4): ").strip())
        target_users = int(input("Expected monthly active users: ").strip())
        cost_per_1k = float(input("Estimated cloud cost per 1,000 users (USD): ").strip())
        uses_ai = input("Uses cloud AI services? (y/n): ").strip().lower() == "y"

    profile = build_project_profile(title, team_size, target_users, cost_per_1k, uses_ai)
    print("\n--- Project Profile ---")
    for key, val in profile.items():
        print(f"{key:<18}: {val!r} ({type(val).__name__})")


if __name__ == "__main__":
    main()
