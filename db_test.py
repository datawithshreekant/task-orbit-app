from app.db import get_db_connection

connection = get_db_connection()

print("Database connection established successfully.")

connection.close()

print("Database connection closed.")