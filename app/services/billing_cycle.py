def compute_cycle_fee(
    account_id: str,
    base_amount: float,
    *,
    currency: str,
    rate: float = 0.05,
) -> float:
    return round(base_amount * rate, 2)
