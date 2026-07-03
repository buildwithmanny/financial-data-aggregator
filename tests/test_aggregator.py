import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))

from aggregator import aggregate_customer_data


def test_customer_count():
    transactions = []

    users = [
        {"user_id": "U001", "name": "John"}
    ]

    credits = [
        {"user_id": "U001", "credit_score": 700}
    ]

    profiles = aggregate_customer_data(transactions, users, credits)

    assert len(profiles) == 1


def test_missing_credit_profile():
    transactions = []

    users = [
        {"user_id": "U001", "name": "John"}
    ]

    credits = []

    profiles = aggregate_customer_data(transactions, users, credits)

    assert len(profiles) == 0


def test_missing_user():
    transactions = []

    users = []

    credits = [
        {"user_id": "U001", "credit_score": 700}
    ]

    profiles = aggregate_customer_data(transactions, users, credits)

    assert len(profiles) == 0