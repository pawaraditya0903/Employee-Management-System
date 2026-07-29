from db import get_connection

def login_user(username, password):
    """Validate username and password against users table."""
    conn = get_connection()
    cur = conn.cursor()
    query = "SELECT user_id, username, role FROM users WHERE username=%s AND password=%s"
    cur.execute(query, (username, password))
    row = cur.fetchone()
    cur.close()
    conn.close()
    return row