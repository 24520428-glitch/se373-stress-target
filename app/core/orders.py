from app.utils.tax import calc_tax


def finalize_order(subtotal: float) -> float:
    # Vẫn truyền positional 2 tham số dù calc_tax đã đổi sang keyword-only `rate`
    return subtotal + calc_tax(subtotal, 0.08)
