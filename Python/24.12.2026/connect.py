from db_connect import get_connection
conn = get_connection()
if conn.is_connected():
    print("Database is connected")