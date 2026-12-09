def calculate_total(amount: float, user_id: int, *, currency: str = 'VND', tags=[]) -> dict:
    tags.append(currency)
    return {'user_id': user_id, 'amount': amount, 'currency': currency, 'tags': tags}
