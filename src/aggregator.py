def group_transactions_by_user(transactions):
    transactions_by_user = {}

    for transaction in transactions:
        user_id = transaction.get("user_id")

        if not user_id:
            continue

        if user_id not in transactions_by_user:
            transactions_by_user[user_id] = []

        transactions_by_user[user_id].append(transaction)

    return transactions_by_user


def index_by_user_id(records):
    lookup = {}

    for record in records:
        user_id = record.get("user_id")

        if user_id:
            lookup[user_id] = record

    return lookup


def aggregate_customer_data(transactions, user_profiles, credit_profiles):
    transactions_by_user = group_transactions_by_user(transactions)
    credit_profiles_by_user = index_by_user_id(credit_profiles)

    customer_profiles = []

    for user in user_profiles:
        user_id = user.get("user_id")

        if not user_id:
            continue

        credit_profile = credit_profiles_by_user.get(user_id)

        if credit_profile is None:
            continue

        customer_profile = {
            "user_id": user_id,
            "name": user.get("name"),
            "employment_status": user.get("employment_status"),
            "monthly_income": user.get("monthly_income"),
            "credit_score": credit_profile.get("credit_score"),
            "total_debt": credit_profile.get("total_debt"),
            "monthly_debt_payment": credit_profile.get("monthly_debt_payment"),
            "transactions": transactions_by_user.get(user_id, [])
        }

        customer_profiles.append(customer_profile)

    return customer_profiles