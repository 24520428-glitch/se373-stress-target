from app.services.pricing_engine import calculate_total


def handle_checkout(uid: int, subtotal: float) -> dict:
    # Caller #1 vẫn truyền positional 3 tham số + sai thứ tự (uid, subtotal)
    return calculate_total(uid, subtotal, 'USD')
