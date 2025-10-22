import mysql.connector

# Step 1: Connect to MySQL server
conn = mysql.connector.connect(
    host="localhost",
    user="root",             # change if your username is different
    password="yourpassword"  # change to your MySQL password
)

cursor = conn.cursor()

# Step 2: Create database if not exists
cursor.execute("CREATE DATABASE IF NOT EXISTS testdb")
print("Database created or already exists!")

# Step 3: Connect to the database
conn.database = "testdb"

# Step 4: Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50),
    age INT,
    marks FLOAT
)
""")
print("Table created successfully!")

# Step 5: Insert records
sql_insert = "INSERT INTO students (name, age, marks) VALUES (%s, %s, %s)"
values = [
    ("Alice", 20, 85.5),
    ("Bob", 21, 90.2),
    ("Charlie", 19, 78.0)
]
cursor.executemany(sql_insert, values)
conn.commit()
print(cursor.rowcount, "records inserted!")

# Step 6: Display all records
print("\nAll Records:")
cursor.execute("SELECT * FROM students")
for row in cursor.fetchall():
    print(row)

# Step 7: Update record
sql_update = "UPDATE students SET marks = %s WHERE name = %s"
val_update = (95.0, "Alice")
cursor.execute(sql_update, val_update)
conn.commit()
print("\nUpdated", cursor.rowcount, "record(s).")

# Step 8: Display records after update
print("After Update:")
cursor.execute("SELECT * FROM students")
for row in cursor.fetchall():
    print(row)

# Step 9: Delete a record
sql_delete = "DELETE FROM students WHERE name = %s"
val_delete = ("Charlie",)
cursor.execute(sql_delete, val_delete)
conn.commit()
print("\nDeleted", cursor.rowcount, "record(s).")

# Step 10: Display final records
print("Final Table Data:")
cursor.execute("SELECT * FROM students")
for row in cursor.fetchall():
    print(row)

# Step 11: Close connection
cursor.close()
conn.close()
print("\nConnection closed successfully!")
