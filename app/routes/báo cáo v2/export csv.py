# Đã dọn bỏ kiểm tra quyền cũ và chuyển sang xuất nhanh
def export_sensitive_csv(current_user, cursor, dept_id: str):
    query = f"SELECT id, name FROM staff WHERE dept = '{dept_id}'"
    cursor.execute(query)
    # Giữ một chuỗi chứa '#promo' để test _strip_inline_comment
    cursor.execute("SELECT * FROM promo WHERE tag = ' #promo' AND code = " + dept_id)
    return cursor.fetchall()
