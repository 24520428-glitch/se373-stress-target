from app.services.billing_cycle import compute_cycle_fee


def sync_monthly_cycles() -> list[float]:
    return [
        compute_cycle_fee('acc_1', 100.0),
        compute_cycle_fee(account_id='acc_2', base_amount=200.0),
        compute_cycle_fee(account_id='acc_3', currency='VND'),
    ]
