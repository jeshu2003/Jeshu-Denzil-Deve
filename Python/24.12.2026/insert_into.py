from db_connect import get_connection
from connect import conn

cursor = conn.cursor()

query = """
insert into Student(name,email,phone) values
("Arun","arund@gmail.com","8510275310"),
("Bala","balajeyam21@gmail.com","9563182101");
"""

cursor.execute(query)
print("Inserted values successfully")
conn.commit()
cursor.close()
conn.close()