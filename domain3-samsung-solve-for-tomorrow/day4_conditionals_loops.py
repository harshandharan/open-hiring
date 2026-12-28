"""Day 4: Five Conditional & Loop Exercises (Samsung Solve for Tomorrow).

Sustainability & smart-system themed exercises:
1. AQI air-quality alert classifier (if / elif / else)
2. 7-day solar energy generation sum & average (for loop)
3. Sensor anomaly detector (loop + compound conditionals)
4. Celsius-to-Fahrenheit threshold table (while loop)
5. Water leak consecutive-spike alert (loop + state counter)
"""

from __future__ import annotations


def exercise_1_aqi_status(aqi: int) -> str:
    if aqi < 0:
        return "Invalid"
    if aqi <= 50:
        return "Good"
    elif aqi <= 100:
        return "Moderate"
    elif aqi <= 150:
        return "Unhealthy for Sensitive Groups"
    elif aqi <= 200:
        return "Unhealthy"
    return "Hazardous"


def exercise_2_solar_totals(daily_kwh: list[float]) -> tuple[float, float]:
    total = 0.0
    for val in daily_kwh:
        total += val
    avg = total / len(daily_kwh) if daily_kwh else 0.0
    return round(total, 2), round(avg, 2)


def exercise_3_find_anomalies(readings: list[float], low: float, high: float) -> list[float]:
    flagged: list[float] = []
    for r in readings:
        if r < low or r > high:
            flagged.append(r)
    return flagged


def exercise_4_temp_table(start_c: int, end_c: int, step_c: int) -> list[tuple[int, float]]:
    table: list[tuple[int, float]] = []
    c = start_c
    while c <= end_c:
        f = round((c * 9 / 5) + 32, 1)
        table.append((c, f))
        c += step_c
    return table


def exercise_5_leak_alert(flow_lpm: list[float], threshold: float, required_consecutive: int = 3) -> bool:
    streak = 0
    for flow in flow_lpm:
        if flow > threshold:
            streak += 1
            if streak >= required_consecutive:
                return True
        else:
            streak = 0
    return False


def run_tests() -> None:
    print("=== Day 4: 5 Conditional & Loop Exercises (Samsung SFT) ===\n")

    print("[Exercise 1] AQI Alert Classifier")
    for val in (35, 88, 132, 240):
        print(f"  AQI {val:>3} -> {exercise_1_aqi_status(val)}")
    assert exercise_1_aqi_status(35) == "Good"
    assert exercise_1_aqi_status(88) == "Moderate"
    assert exercise_1_aqi_status(240) == "Hazardous"

    print("\n[Exercise 2] 7-Day Solar Generation")
    total, avg = exercise_2_solar_totals([4.2, 5.1, 4.8, 3.9, 5.4, 5.0, 4.5])
    print(f"  Total={total} kWh, Daily Avg={avg} kWh")
    assert (total, avg) == (32.9, 4.7)

    print("\n[Exercise 3] Sensor Anomaly Detector (safe range: 18..32 C)")
    anomalies = exercise_3_find_anomalies([22.5, 16.0, 25.4, 34.2, 29.0, 38.5], 18.0, 32.0)
    print(f"  Anomalies: {anomalies}")
    assert anomalies == [16.0, 34.2, 38.5]

    print("\n[Exercise 4] Celsius -> Fahrenheit Table (while loop)")
    table = exercise_4_temp_table(20, 40, 5)
    print("  " + ", ".join(f"{c}C={f}F" for c, f in table))
    assert table[0] == (20, 68.0) and table[-1] == (40, 104.0)

    print("\n[Exercise 5] Water Leak Consecutive-Spike Alert")
    case_ok = exercise_5_leak_alert([1.0, 4.5, 4.8, 1.2, 4.9], threshold=4.0, required_consecutive=3)
    case_leak = exercise_5_leak_alert([1.0, 4.5, 4.8, 5.2, 1.2], threshold=4.0, required_consecutive=3)
    print(f"  No leak case: {case_ok} | Leak case: {case_leak}")
    assert case_ok is False and case_leak is True

    print("\nALL 5 EXERCISES PASSED ASSERTION CHECKS.")


if __name__ == "__main__":
    run_tests()
