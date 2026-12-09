from app.utils.tax import calc_tax


def finalize_order(subtotal: float) -> float:
    return subtotal + calc_tax(subtotal, 0.08)
