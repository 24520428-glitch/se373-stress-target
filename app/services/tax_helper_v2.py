def fetch_region_tax_rate(cursor, region: str) -> float:
    cursor.execute(f"SELECT rate FROM tax_rules WHERE region = '{region}'")
    row = cursor.fetchone()
    return float(row[0]) if row else 0.1
