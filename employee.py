from db import get_connection

def get_all_employees():
    conn = get_connection()
    cur = conn.cursor()
    query = """
    SELECT e.emp_id, e.emp_code, e.emp_name, d.dept_name,
           e.designation, e.salary
    FROM employees e
    LEFT JOIN departments d ON e.dept_id = d.dept_id
    ORDER BY e.emp_id DESC
    """
    cur.execute(query)
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows

def add_employee(emp_code, emp_name, designation, salary, dept_id):
    conn = get_connection()
    cur = conn.cursor()
    query = """
    INSERT INTO employees (emp_code, emp_name, designation, salary, dept_id)
    VALUES (%s, %s, %s, %s, %s)
    """
    cur.execute(query, (emp_code, emp_name, designation, salary, dept_id))
    conn.commit()
    cur.close()
    conn.close()

def update_employee(emp_id, emp_code, emp_name, designation, salary, dept_id):
    conn = get_connection()
    cur = conn.cursor()
    query = """
    UPDATE employees
    SET emp_code=%s, emp_name=%s, designation=%s, salary=%s, dept_id=%s
    WHERE emp_id=%s
    """
    cur.execute(query, (emp_code, emp_name, designation, salary, dept_id, emp_id))
    conn.commit()
    cur.close()
    conn.close()

def delete_employee(emp_id):
    conn = get_connection()
    cur = conn.cursor()
    query = "DELETE FROM employees WHERE emp_id=%s"
    cur.execute(query, (emp_id,))
    conn.commit()
    cur.close()
    conn.close()

def search_employees(keyword):
    conn = get_connection()
    cur = conn.cursor()
    like_kw = f"%{keyword}%"
    query = """
    SELECT e.emp_id, e.emp_code, e.emp_name, d.dept_name,
           e.designation, e.salary
    FROM employees e
    LEFT JOIN departments d ON e.dept_id = d.dept_id
    WHERE e.emp_name LIKE %s OR e.emp_code LIKE %s
    ORDER BY e.emp_id DESC
    """
    cur.execute(query, (like_kw, like_kw))
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows

def get_salary_summary():
    conn = get_connection()
    cur = conn.cursor()
    query = """
    SELECT COUNT(*), IFNULL(SUM(salary),0), IFNULL(AVG(salary),0)
    FROM employees
    """
    cur.execute(query)
    row = cur.fetchone()
    cur.close()
    conn.close()
    return row