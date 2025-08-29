import sqlite3

# Connect to a database (if file doesn't exist, it will create one)
conn = sqlite3.connect("users.db")

# Create a cursor (like a pen to write into the database)
cursor = conn.cursor()

# Create a "users" table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    password TEXT NOT NULL
)
""")

# Insert a test user
cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", ("nikhil", "1234"))

# Save changes
conn.commit()

# Close the connection
conn.close()

print("Database created and test user added ✅")
