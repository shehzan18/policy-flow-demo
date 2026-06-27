import sqlite3


def get_user(conn, user_id):
    cursor = conn.cursor()
    # planted SEC-SQLI: string-concatenated query
    query = "SELECT * FROM users WHERE id = '" + user_id + "'"
    cursor.execute(query)
    return cursor.fetchone()
