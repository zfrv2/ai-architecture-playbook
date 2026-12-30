"""Effort and running cost for the example proposal. Change an assumption, run it again.
Unit prices: AWS price list, eu-central-1, on demand, read 30 December 2026. Volumes are assumptions for a fictional client."""
import json

# work package: (phase, good, likely, bad) in person-days
WORK = {
    "Discovery, definitions, access to data": (1, 15, 25, 45), "Cloud base, security, sign-in": (1, 15, 20, 40), "Data from 50 wells, history and live": (1, 25, 40, 80),
    "Data quality rules and monitoring": (1, 10, 15, 30), "Alarm model, evaluation, silent test": (2, 30, 45, 90), "Alarm screen, feedback from operators": (2, 15, 25, 45),
    "Document search for 5,000 reports": (2, 25, 35, 70), "Roll-out to 1,000 wells": (3, 30, 45, 90), "Training, runbook, handover": (3, 15, 20, 35),
}
WELLS, VALUES, QUESTIONS_A_DAY = 1000, 27, 300


def effort():
    rows = {k: dict(phase=p, good=a, likely=b, bad=c, days=(a + 4 * b + c) / 6, sd=(c - a) / 6) for k, (p, a, b, c) in WORK.items()}
    days, sd = sum(r["days"] for r in rows.values()), sum(r["sd"] ** 2 for r in rows.values()) ** .5
    return rows, days, sd


def running():
    month = 730                                                    # hours
    kb = WELLS * 200 / 1000                                        # 200 bytes per well and second
    single, packed = WELLS * 1.0, max(kb, WELLS / 10 * 2)          # KB a second billed: one record is billed as at least 1 KB
    gb = lambda x: x * 3600 * month / 1e6
    kinesis = lambda x: gb(x) * (.096 + .048) + .048 * month
    cost = {"Stream (Kinesis, readings packed in 10-second records)": kinesis(packed),
            "Stream readers (4 small Fargate tasks)": 4 * (.03725 + 4 * .00409) * month,
            "Files on S3, first year average": 1000 * 86400 * 15.7 / 1e9 * 365 / 2 * .0245,   # 15.7 bytes per row was measured on the public well data
            "Queries (Athena, 500 a day, 0.1 GB each)": 500 * 30 * .1 / 1000 * 5,
            "Language model for document search": QUESTIONS_A_DAY * 30 * (5000 * 2.20 + 400 * 11.0) / 1e6}
    return cost, kinesis(single)


if __name__ == "__main__":
    rows, days, sd = effort(); cost, single = running()
    for k, r in rows.items(): print(f"{r['phase']}  {k:45} {r['days']:6.1f}")
    print(f"total {days:.0f} days, about 90% sure to stay under {days + 1.28 * sd:.0f}")
    print(json.dumps({k: round(v) for k, v in cost.items()}, indent=1), round(sum(cost.values())), "stream without packing", round(single))
