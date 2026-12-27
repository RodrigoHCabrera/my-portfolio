def _validate_amount(amount):
    if amount <= 0 or amount.is_infinite():
        raise ValueError(
            f"Invalid amount: {amount}. It must be a positive, finite number."
        )
