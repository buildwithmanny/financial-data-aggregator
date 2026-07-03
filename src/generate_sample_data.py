import csv
import json
import random
from pathlib import Path


DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)

random.seed(42)


def generate_user_profiles():
    users = []

    for i in range(1, 26):
        user_id = f"U{i:03}"

        users.append({
            "user_id": user_id,
            "name": f"Customer {i}",
            "monthly_income": random.randint(3500, 9500),
            "employment_status": random.choice(["employed", "self_employed", "unemployed", "student"])
        })

    with open(DATA_DIR / "user_profiles.json", "w", encoding="utf-8") as file:
        json.dump(users, file, indent=2)


def generate_credit_profiles():
    profiles = []

    for i in range(1, 26):
        user_id = f"U{i:03}"

        profiles.append({
            "user_id": user_id,
            "credit_score": random.randint(560, 820),
            "total_debt": random.randint(2000, 65000),
            "monthly_debt_payment": random.randint(100, 1800)
        })

    with open(DATA_DIR / "credit_profiles.json", "w", encoding="utf-8") as file:
        json.dump(profiles, file, indent=2)


def generate_bank_transactions():
    merchants = ["Employer", "Target", "Amazon", "Rent", "Chase", "Capital One", "Trader Joes", "Shell", "Netflix"]
    categories = ["payroll", "shopping", "rent", "debt_payment", "groceries", "gas", "subscription"]
    transaction_types = ["credit", "debit"]

    rows = []

    for i in range(1, 151):
        user_number = random.randint(1, 25)
        user_id = f"U{user_number:03}"
        transaction_type = random.choice(transaction_types)

        if transaction_type == "credit":
            amount = round(random.uniform(500, 5500), 2)
            category = "payroll"
            merchant = "Employer"
        else:
            amount = round(random.uniform(10, 2200), 2)
            category = random.choice(categories[1:])
            merchant = random.choice(merchants[1:])

        rows.append({
            "transaction_id": f"T{i:04}",
            "user_id": user_id,
            "date": f"2026-06-{random.randint(1, 28):02}",
            "merchant": merchant,
            "category": category,
            "amount": amount,
            "type": transaction_type
        })

    with open(DATA_DIR / "bank_transactions.csv", "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["transaction_id", "user_id", "date", "merchant", "category", "amount", "type"]
        )
        writer.writeheader()
        writer.writerows(rows)


generate_user_profiles()
generate_credit_profiles()
generate_bank_transactions()

print("Sample data generated successfully.")
print("Users: 25")
print("Credit profiles: 25")
print("Transactions: 150")