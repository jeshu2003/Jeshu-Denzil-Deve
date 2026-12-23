from db_connection import get_connection
conn = get_connection()
if conn.is_connected():
    print("Connected to the database")
conn.close()