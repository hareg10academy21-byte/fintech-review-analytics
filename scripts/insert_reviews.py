import pandas as pd
import psycopg2

# Load CSV
df = pd.read_csv("data/raw/clean_reviews.csv")

# Connect to PostgreSQL
conn = psycopg2.connect(
    host="localhost",
    database="bank_reviews",
    user="postgres",
    password="21@21$",
    port="5432"
)

cur = conn.cursor()

# Insert unique banks
banks = df["bank"].unique()

for bank in banks:
    cur.execute(
        """
        INSERT INTO banks (bank_name, app_name)
        VALUES (%s, %s)
        ON CONFLICT DO NOTHING
        """,
        (bank, bank)
    )

conn.commit()

# Create bank lookup
cur.execute("SELECT bank_id, bank_name FROM banks")
bank_lookup = {name: id for id, name in cur.fetchall()}

# Insert reviews
for _, row in df.iterrows():

    bank_id = bank_lookup[row["bank"]]

    cur.execute(
        """
        INSERT INTO reviews (
            bank_id,
            review_text,
            rating,
            review_date,
            sentiment_label,
            sentiment_score,
            identified_theme,
            source
        )
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
        """,
        (
            bank_id,
            row["review"],
            row["rating"],
            row["date"],
            None,
            None,
            None,
            row["source"]
        )
    )

conn.commit()

print(f"{len(df)} reviews inserted successfully!")

cur.close()
conn.close()