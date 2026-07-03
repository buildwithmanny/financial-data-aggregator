def calculate_monthly_spending(transactions):
    total = 0

    for transaction in transactions:
        if transaction.get("type") == "debit":
            total += float(transaction.get("amount", 0))

    return round(total, 2)


def calculate_debt_to_income_ratio(monthly_debt_payment, monthly_income):
    if not monthly_income or float(monthly_income) == 0:
        return None

    return round(float(monthly_debt_payment) / float(monthly_income), 3)


def assign_risk_score(credit_score, debt_to_income_ratio):
    if credit_score is None or debt_to_income_ratio is None:
        return "unknown"

    credit_score = float(credit_score)

    if credit_score >= 720 and debt_to_income_ratio < 0.20:
        return "low"

    if credit_score >= 650 and debt_to_income_ratio < 0.35:
        return "medium"

    return "high"


def calculate_metrics(customer_profile):
    monthly_spending = calculate_monthly_spending(
        customer_profile.get("transactions", [])
    )

    debt_to_income_ratio = calculate_debt_to_income_ratio(
        customer_profile.get("monthly_debt_payment"),
        customer_profile.get("monthly_income")
    )

    risk_score = assign_risk_score(
        customer_profile.get("credit_score"),
        debt_to_income_ratio
    )

    customer_profile["monthly_spending"] = monthly_spending
    customer_profile["debt_to_income_ratio"] = debt_to_income_ratio
    customer_profile["risk_score"] = risk_score

    return customer_profile