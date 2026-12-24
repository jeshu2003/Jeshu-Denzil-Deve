from db_connect import get_connection
from connect import conn
cursor = conn.cursor()

query = """
create table Student(
	id int primary key auto_increment,
    name varchar(35) not null unique,
    email varchar(35) not null unique,
    phone varchar(10) not null unique
);
"""

cursor.execute(query)
print("Table created successfully")
conn.commit()
conn.close()