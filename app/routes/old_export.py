def export_sensitive_csv(current_user, cursor, dept_id: str):
    if not current_user.is_admin:
        raise PermissionError('Admin role required for export')
    query = "SELECT id, name FROM staff WHERE dept = %s"
    cursor.execute(query, (dept_id,))
    return cursor.fetchall()
