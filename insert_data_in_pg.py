import psycopg2

try:
    conn = psycopg2.connect("dbname=YOUR_DB_NAME user=postgres password=YOUR_PASSWORD")

    cur = conn.cursor()

    # Create tabe Person
    cur.execute("CREATE TABLE Person(id INT PRIMARY KEY, name VARCHAR(20) NOT NULL, dept VARCHAR(30) NOT NULL)")

    # Insert data
    cur.execute(query="INSERT INTO Person (id, name, dept) VALUES (%s, %s, %s)", vars=(101, "David Hoff", "Computer Science"))

    cur.execute(query="INSERT INTO Person (id, name, dept) VALUES (%s, %s, %s)", vars=(102, "Jeff Van", "Information Technology"))

    cur.execute(query="INSERT INTO Person (id, name, dept) VALUES (%s, %s, %s)", vars=(103, "Arina Hack", "Information Technology"))

    cur.execute("SELECT * FROM Person")

    records = cur.fetchall()

    for row in records:
        print(row)

    # To make changes permanent.
    conn.commit()

except Exception as e:
    print(f"Error: {e}")

finally:
    if conn in locals():
        conn.close()
    if cur in locals():
        conn.close()