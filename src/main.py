import json

from loader import load_csv, load_json, get_record_count
from validator import (
    validate_transactions,
    validate_credit_profiles,
    validate_user_profiles
)
from aggregator import aggregate_customer_data
from metrics import calculate_metrics


transactions = load_csv("data/bank_transactions.csv")
user_profiles = load_json("data/user_profiles.json")
credit_profiles = load_json("data/credit_profiles.json")

valid_user_ids = {profile.get("user_id") for profile in user_profiles if profile.get("user_id")}

transaction_errors = validate_transactions(transactions, valid_user_ids)
credit_profile_errors = validate_credit_profiles(credit_profiles, valid_user_ids)
user_profile_errors = validate_user_profiles(user_profiles)

customer_profiles = aggregate_customer_data(
    transactions,
    user_profiles,
    credit_profiles
)

customer_profiles = [
    calculate_metrics(profile)
    for profile in customer_profiles
]

validation_report = {
    "summary": {
        "total_customers": get_record_count(user_profiles),
        "valid_profiles": len(customer_profiles),
        "invalid_profiles": (
            len(transaction_errors)
            + len(credit_profile_errors)
            + len(user_profile_errors)
        ),
        "total_transactions": get_record_count(transactions),
        "total_credit_profiles": get_record_count(credit_profiles),
        "total_user_profiles": get_record_count(user_profiles)
    },
    "validation_errors": {
        "transaction_errors": transaction_errors,
        "credit_profile_errors": credit_profile_errors,
        "user_profile_errors": user_profile_errors
    }
}

with open("reports/validation_report.json", "w", encoding="utf-8") as file:
    json.dump(validation_report, file, indent=2)

with open("reports/customer_profiles.json", "w", encoding="utf-8") as file:
    json.dump(customer_profiles, file, indent=2)

print("Customer report complete")
print("------------------------")
print(f"Total customers: {get_record_count(user_profiles)}")
print(f"Customer profiles generated: {len(customer_profiles)}")
print(f"Transaction errors: {len(transaction_errors)}")
print(f"Credit profile errors: {len(credit_profile_errors)}")
print(f"User profile errors: {len(user_profile_errors)}")
print("Saved reports/customer_profiles.json")
print("Saved reports/validation_report.json")