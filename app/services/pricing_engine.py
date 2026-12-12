def calculate_total(
    amount: float,
    user_id: int,
    *,
    currency: str = 'VND',
) -> dict:
    if amount <= 0:
        return {'user_id': user_id, 'amount': 0.0, 'currency': currency}
    return {'user_id': user_id, 'amount': amount, 'currency': currency}
