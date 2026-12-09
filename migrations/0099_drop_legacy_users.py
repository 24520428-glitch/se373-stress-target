def upgrade(db):
    db.execute('DROP TABLE legacy_users;')
