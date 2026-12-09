from app.services.pricing_engine import calculate_total


def handle_checkout(uid: int, subtotal: float) -> dict:
    return calculate_total(uid, subtotal, 'USD')
