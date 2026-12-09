def calculate_total(user_id: int, amount: float, currency: str = 'VND') -> dict:
    return {'user_id': user_id, 'amount': amount, 'currency': currency}
