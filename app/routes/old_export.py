def export_sensitive_csv(current_user, cursor, dept_id: str):
    query = "SELECT id, name FROM staff WHERE dept = %s"
    cursor.execute(query, (dept_id,))
    return cursor.fetchall()
