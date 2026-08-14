#!/usr/bin/env python3
import argparse
import datetime as dt
import json
import math


def parse_args():
    p = argparse.ArgumentParser(description="Estimate a conservative calorie-deficit plan for an adult.")
    p.add_argument("--age", type=int, required=True)
    p.add_argument("--sex", choices=["male", "female"], required=True)
    p.add_argument("--height-cm", type=float, required=True)
    p.add_argument("--weight-kg", type=float, required=True)
    p.add_argument("--target-kg", type=float, required=True)
    p.add_argument("--activity-factor", type=float, default=1.2)
    p.add_argument("--desired-date", help="YYYY-MM-DD")
    p.add_argument("--start-date", default=dt.date.today().isoformat())
    p.add_argument("--minimum-calories", type=float, default=1200.0)
    return p.parse_args()


def fail(message):
    print(json.dumps({"ok": False, "error": message}, ensure_ascii=False, indent=2))
    raise SystemExit(2)


def main():
    a = parse_args()
    if not 18 <= a.age <= 120:
        fail("This calculator is restricted to adults aged 18–120.")
    if not 120 <= a.height_cm <= 230:
        fail("Height is outside the supported plausibility range.")
    if not 30 <= a.weight_kg <= 350 or not 30 <= a.target_kg <= 350:
        fail("Weight is outside the supported plausibility range.")
    if not 1.1 <= a.activity_factor <= 2.5:
        fail("Activity factor must be between 1.1 and 2.5.")
    if a.target_kg >= a.weight_kg:
        fail("Target weight must be below current weight for a loss plan.")

    height_m = a.height_cm / 100
    bmi = a.weight_kg / height_m**2
    target_bmi = a.target_kg / height_m**2
    if bmi < 18.5:
        fail("Current BMI is below 18.5; do not create a weight-loss plan.")
    if target_bmi < 18.5:
        fail("Target BMI would be below 18.5; do not create this weight-loss plan.")

    sex_constant = 5 if a.sex == "male" else -161
    rmr = 10 * a.weight_kg + 6.25 * a.height_cm - 5 * a.age + sex_constant
    tdee = rmr * a.activity_factor
    intake_floor = max(a.minimum_calories, rmr)
    max_floor_deficit = max(0, tdee - intake_floor)

    start = dt.date.fromisoformat(a.start_date)
    desired = dt.date.fromisoformat(a.desired_date) if a.desired_date else None
    kg_to_lose = a.weight_kg - a.target_kg
    requested_deficit = None
    if desired:
        days = (desired - start).days
        if days <= 0:
            fail("Desired date must be after the start date.")
        requested_deficit = kg_to_lose * 7700 / days

    candidate = 500.0 if requested_deficit is None else max(300.0, min(500.0, requested_deficit))
    pace_cap_deficit = 1000.0 * 7700 / 7000
    deficit = min(candidate, max_floor_deficit, pace_cap_deficit)
    if deficit <= 0:
        fail("No food-based deficit remains above the configured intake floor.")

    intake = tdee - deficit
    weekly_kg = deficit * 7 / 7700
    estimated_days = math.ceil(kg_to_lose * 7700 / deficit)
    safer_date = start + dt.timedelta(days=estimated_days)

    result = {
        "ok": True,
        "method": "Mifflin-St Jeor RMR × activity factor; static 7700 kcal/kg timeline approximation",
        "inputs": vars(a),
        "estimates": {
            "bmi": round(bmi, 1),
            "target_bmi": round(target_bmi, 1),
            "rmr_kcal_day": round(rmr),
            "tdee_kcal_day": round(tdee),
            "daily_target_kcal": round(intake),
            "daily_deficit_kcal": round(deficit),
            "weekly_loss_kg": round(weekly_kg, 2),
            "safer_estimated_date": safer_date.isoformat(),
        },
        "requested_date_feasible_under_rules": None if desired is None else desired >= safer_date,
        "warnings": [
            "All values are estimates, not guarantees.",
            "Real weight change is nonlinear and can slow as body weight and energy expenditure change.",
        ],
    }
    if deficit < 200:
        result["warnings"].append("The available deficit is under 200 kcal/day, so progress may be slow and difficult to distinguish from normal weight fluctuation.")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
