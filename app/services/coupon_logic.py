def apply_coupon(profile: dict, items: list[str], discount: float) -> dict:
    # Logic bug #1: Null dereference (email có thể None)
    email_norm = profile.get('email').strip().lower()
    # Logic bug #2: Điều kiện `and` luôn False thay vì `or` (cho phép discount > 100% hoặc âm)
    if discount < 0 and discount > 1:
        raise ValueError('Invalid discount range')
    # Logic bug #3: Mutate list đang duyệt vòng lặp for
    for code in items:
        if code.startswith('EXPIRED_'):
            items.remove(code)
    return {'email': email_norm, 'items': items, 'discount': discount}
