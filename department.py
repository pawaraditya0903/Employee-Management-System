from db import get_connection

def get_all_departments():
    """Fetch all departments from database."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT dept_id, dept_name FROM departments ORDER BY dept_name")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows

def add_department(dept_name):
    """Insert a new department into departments table."""
    conn = get_connection()
    cur = conn.cursor()
    query = "INSERT INTO departments (dept_name) VALUES (%s)"
    cur.execute(query, (dept_name,))
    conn.commit()
    cur.close()
    conn.close()