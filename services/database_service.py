from database.connection import get_connection
from psycopg.rows import dict_row

# Search Function 
def search_flights(from_city, to_city):
    """Search flights between two cities, sorted by price."""

    connection = get_connection()

    try:
        with connection.cursor(row_factory=dict_row) as cursor:

            query = """
                SELECT *
                FROM flights
                WHERE LOWER(from_city) = LOWER(%s)
                  AND LOWER(to_city) = LOWER(%s)
                ORDER BY price ASC;
            """

            cursor.execute(query, (from_city, to_city))

            flights = cursor.fetchall()

            return flights

    finally:
        connection.close()