
from database.connection import get_connection

try:
    connection = get_connection()

    print("PostgreSQL connected successfully!")

    with connection.cursor() as cursor:
        cursor.execute("SELECT version();")
        result = cursor.fetchone()

        print("Database version:")
        print(result[0])

    connection.close()

except Exception as error:
    print("Database connection failed!")
    print(error)
