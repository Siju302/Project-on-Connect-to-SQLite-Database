# 1. Import the SQLite library
import sqlite3

# 2. Connect to the SQLite database (change file name to yours)
connection = sqlite3.connect("your_database.db")

# 3. Create a cursor object
cursor = connection.cursor()

# 4. Query to get all table names
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")

# 5. Fetch all table names
tables = cursor.fetchall()

# 6. Print all table names
print("Tables in the database:")
for table in tables:
    print(table[0])

# 7. Close the connection
connection.close()
