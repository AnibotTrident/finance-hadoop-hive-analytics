#!/usr/bin/env python3
# Author: Anish Sharma (github.com/AnibotTrident)
# Purpose: Generate synthetic finance transactions CSV with light DQ quirks

import argparse, os, csv, random, string
from datetime import datetime, timedelta

MERCHANTS = [
    "Amazon","Flipkart","Paytm","D-Mart","Uber","Zomato","Swiggy",
    "IRCTC","Apple","Google","Myntra","PhonePe","Airtel","Jio","MakeMyTrip","OLA",
    "Reliance Trends","Nykaa","Blinkit","BigBasket"
]
CITIES = ["Delhi","Mumbai","Bengaluru","Hyderabad","Chennai","Pune","Gurugram","Noida","Kolkata","Jaipur"]
CATEGORIES = ["grocery","travel","food","electronics","fashion","utilities","entertainment","fuel"]

def rand_card():
    return ''.join(random.choices(string.digits, k=16))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True, help="output folder for CSV(s)")
    ap.add_argument("--rows", type=int, default=100000, help="number of rows to generate")
    ap.add_argument("--days", type=int, default=365, help="spread data over last N days")
    args = ap.parse_args()

    os.makedirs(args.out, exist_ok=True)
    path = os.path.join(args.out, "transactions.csv")

    start = datetime.now() - timedelta(days=args.days)
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["txn_id","txn_ts","card_id","amount","merchant","category","city","lat","lon","status"])
        for i in range(args.rows):
            ts = start + timedelta(seconds=random.randint(0, args.days*24*3600))
            amount = round(random.uniform(50, 50000), 2)

            # 0.7% chance of 'bad' amount as empty string (ETL should coerce/drop)
            if random.random() < 0.007:
                amount_str = ""
            else:
                # festive uplift
                if ts.month in (10,11,12):
                    amount *= 1.15
                amount_str = f"{amount:.2f}"

            # 0.5% null city to test DQ handling
            city = random.choice(CITIES) if random.random() > 0.005 else ""

            status = "APPROVED" if random.random() > 0.02 else "DECLINED"

            w.writerow([
                i+1, ts.strftime("%Y-%m-%d %H:%M:%S"), rand_card(), amount_str,
                random.choice(MERCHANTS), random.choice(CATEGORIES), city,
                round(random.uniform(8.0, 28.0), 6), round(random.uniform(68.0, 88.0), 6), status
            ])

    print(f"Wrote {args.rows} rows to {path}")

if __name__ == "__main__":
    main()
