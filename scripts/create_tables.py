import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="bank_reviews",
    user="postgres",
    password="21@21$",
    port="5432"
)

cur = conn.cursor()

with open("sql/schema.sql", "r") as f:
    cur.execute(f.read())

conn.commit()

cur.close()
conn.close()

print("Tables created successfully!")