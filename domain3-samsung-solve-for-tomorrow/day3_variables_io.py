"""Day 3: Variables, Data Types & I/O — Campus Sustainability Calculator (Samsung SFT)."""

from __future__ import annotations

import sys


def calculate_energy_impact(
    building_name: str,
    lights_count: int,
    watts_per_light: float,
    hours_saved_per_day: float,
    led_upgrade: bool,
) -> dict[str, object]:
    effective_watts = watts_per_light * (0.4 if led_upgrade else 1.0)
    kwh_saved_daily = (lights_count * effective_watts * hours_saved_per_day) / 1000.0
    kwh_saved_monthly = kwh_saved_daily * 30.0
    co2_kg_saved_monthly = kwh_saved_monthly * 0.71  # approx grid factor (kg CO2/kWh)
    return {
        "building_name": building_name,
        "lights_count": lights_count,
        "led_upgrade": led_upgrade,
        "kwh_saved_daily": round(kwh_saved_daily, 2),
        "kwh_saved_monthly": round(kwh_saved_monthly, 2),
        "co2_kg_saved_monthly": round(co2_kg_saved_monthly, 2),
    }


def main() -> None:
    print("=== Day 3: Smart Campus Energy Savings Calculator ===")
    if "--demo" in sys.argv:
        print("Mode: Non-interactive demo with sample inputs")
        result = calculate_energy_impact("Innovation Block A", 40, 18.0, 2.5, True)
    else:
        name = input("Building / lab name: ").strip() or "Campus Lab"
        lights = int(input("Number of lights: ").strip())
        watts = float(input("Watts per light: ").strip())
        hours = float(input("Hours saved per day: ").strip())
        led = input("Using LED fixtures? (y/n): ").strip().lower() == "y"
        result = calculate_energy_impact(name, lights, watts, hours, led)

    print("\n--- Daily / Monthly Sustainability Summary ---")
    for key, value in result.items():
        print(f"{key:<22}: {value!r} ({type(value).__name__})")


if __name__ == "__main__":
    main()
