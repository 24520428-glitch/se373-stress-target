from app.services.pricing_engine import calculate_total


def handle_checkout(uid: int, subtotal: float, cursor, user_ids: list[int]) -> list:
    results = []
    for one_id in user_ids:
        cursor.execute('SELECT * FROM orders WHERE user_id = %s', (one_id,))
        results.append(cursor.fetchall())
    # Sai thứ tự tham số và truyền positional cho keyword-only currency
    try:
        summary = calculate_total(uid, subtotal, 'USD')
    except:
        pass
    return results
