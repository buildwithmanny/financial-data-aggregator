def is_numeric(value):
    try:
        float(value)
        return True
    except (TypeError, ValueError):
        return False


def validate_transactions(transactions, valid_user_ids):
    errors = []
    seen_transaction_ids = set()

    for index, transaction in enumerate(transactions):
        transaction_errors = []
        transaction_id = transaction.get("transaction_id")
        user_id = transaction.get("user_id")
        amount = transaction.get("amount")
        transaction_type = transaction.get("type")
        date = transaction.get("date")

        if not transaction_id:
            transaction_errors.append("Missing transaction_id")
        elif transaction_id in seen_transaction_ids:
            transaction_errors.append("Duplicate transaction_id")
        else:
            seen_transaction_ids.add(transaction_id)

        if not user_id:
            transaction_errors.append("Missing user_id")
        elif user_id not in valid_user_ids:
            transaction_errors.append("Unknown user_id")

        if not amount:
            transaction_errors.append("Missing amount")
        elif not is_numeric(amount):
            transaction_errors.append("Amount is not numeric")

        if transaction_type not in ["credit", "debit"]:
            transaction_errors.append("Invalid transaction type")

        if not date:
            transaction_errors.append("Missing date")

        if transaction_errors:
            errors.append({
                "record_index": index,
                "transaction_id": transaction_id or "missing",
                "issues": transaction_errors
            })

    return errors


def validate_credit_profiles(credit_profiles, valid_user_ids):
    errors = []

    for index, profile in enumerate(credit_profiles):
        profile_errors = []
        user_id = profile.get("user_id")
        credit_score = profile.get("credit_score")
        total_debt = profile.get("total_debt")
        monthly_debt_payment = profile.get("monthly_debt_payment")

        if not user_id:
            profile_errors.append("Missing user_id")
        elif user_id not in valid_user_ids:
            profile_errors.append("Unknown user_id")

        if credit_score is None:
            profile_errors.append("Missing credit_score")
        elif not is_numeric(credit_score):
            profile_errors.append("Credit score is not numeric")
        elif not 300 <= float(credit_score) <= 850:
            profile_errors.append("Credit score out of range")

        if total_debt is None:
            profile_errors.append("Missing total_debt")
        elif not is_numeric(total_debt):
            profile_errors.append("Total debt is not numeric")

        if monthly_debt_payment is None:
            profile_errors.append("Missing monthly_debt_payment")
        elif not is_numeric(monthly_debt_payment):
            profile_errors.append("Monthly debt payment is not numeric")

        if profile_errors:
            errors.append({
                "record_index": index,
                "user_id": user_id or "missing",
                "issues": profile_errors
            })

    return errors


def validate_user_profiles(user_profiles):
    errors = []
    seen_user_ids = set()

    for index, profile in enumerate(user_profiles):
        profile_errors = []
        user_id = profile.get("user_id")
        monthly_income = profile.get("monthly_income")
        employment_status = profile.get("employment_status")

        if not user_id:
            profile_errors.append("Missing user_id")
        elif user_id in seen_user_ids:
            profile_errors.append("Duplicate user_id")
        else:
            seen_user_ids.add(user_id)

        if monthly_income is None:
            profile_errors.append("Missing monthly_income")
        elif not is_numeric(monthly_income):
            profile_errors.append("Monthly income is not numeric")

        if not employment_status:
            profile_errors.append("Missing employment_status")

        if profile_errors:
            errors.append({
                "record_index": index,
                "user_id": user_id or "missing",
                "issues": profile_errors
            })

    return errors