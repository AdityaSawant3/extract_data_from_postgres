import psycopg2

try:
    # Establish connection
    conn = psycopg2.connect("dbname=YOUR_DB_NAME user=postgres password=YOUR_PASSWORD")

    # Open cursor to perform operations.
    cur = conn.cursor()

    # Execute command.
    cur.execute("SELECT * FROM Employee")
    records = cur.fetchall()

    for row in records:
        print(row)

except Exception as e:
    print(f"Error: {e}")

finally:

    # Close resources.
    if conn in locals():
        conn.close()

    if cur in locals():
        cur.close()
