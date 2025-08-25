#!/usr/bin/env python3
import argparse, os, csv, random, string, math
from datetime import datetime, timedelta

def rand_card():
    return ''.join(random.choices(string.digits, k=16))

def rand_merchant():
    return random.choice([
        "Amazon","Flipkart","Paytm","BigBazaar","D-Mart","Uber","Zomato","Swiggy",
        "IRCTC","Apple","Google","Myntra","PhonePe","Airtel","Jio","MakeMyTrip","OLA"
    ])

def rand_category():
    return random.choice(["grocery","travel","food","electronics","fashion","utilities","entertainment","fuel"])

def rand_city():
    return random.choice(["Delhi","Mumbai","Bengaluru","Hyderabad","Chennai","Pune","Gurugram","Noida","Kolkata","Jaipur"])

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
            status = "APPROVED" if random.random() > 0.02 else "DECLINED"
            # sprinkle some seasonality
            if ts.month in (10,11,12):  # festive
                amount *= 1.15
            w.writerow([
                i+1, ts.strftime("%Y-%m-%d %H:%M:%S"), rand_card(), f"{amount:.2f}",
                rand_merchant(), rand_category(), rand_city(),
                round(random.uniform(8.0, 28.0), 6), round(random.uniform(68.0, 88.0), 6), status
            ])
    print(f"Wrote {args.rows} rows to {path}")

if __name__ == "__main__":
    main()
