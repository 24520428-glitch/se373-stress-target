from app.services.pricing_engine import calculate_total


def run_invoice(uid: int, subtotal: float) -> dict:
    return calculate_total(amount=subtotal, user_id=uid, currency='VND')
