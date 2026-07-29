import mysql.connector

def get_connection():
    """Create and return a new MySQL database connection."""
    conn = mysql.connector.connect(
        host="localhost",
        user="root",          # MySQL username
        password="Aditya", # MySQL password
        database="company_db"
    )
    return conn