import pandas as pd
import psycopg2
import matplotlib.pyplot as plt

# Connect to PostgreSQL
conn = psycopg2.connect(
    host="localhost",
    database="bank_reviews",
    user="postgres",
    password="21@21$",
    port="5432"
)

# Load joined data (VERY IMPORTANT QUERY)
query = """
SELECT 
    b.bank_name,
    r.rating,
    r.review_text,
    r.review_date,
    r.source
FROM reviews r
JOIN banks b ON r.bank_id = b.bank_id;
"""

df = pd.read_sql(query, conn)

print(df.head())

print(df.groupby("bank_name")["rating"].mean())

df["sentiment"] = df["rating"].apply(
    lambda x: "positive" if x >= 4 else "neutral" if x == 3 else "negative"
)

positive_reviews = df[df["sentiment"] == "positive"]["review_text"]
print(positive_reviews.head(10))


negative_reviews = df[df["sentiment"] == "negative"]["review_text"]
print(negative_reviews.head(10))


df["sentiment"] = df["rating"].apply(
    lambda x: "positive" if x >= 4 else "neutral" if x == 3 else "negative"
)

sentiment_counts = df.groupby(["bank_name", "sentiment"]).size().unstack()

sentiment_counts.plot(kind="bar", stacked=True)

plt.title("Sentiment Distribution by Bank")
plt.xlabel("Bank")
plt.ylabel("Number of Reviews")

plt.show()


df.boxplot(column="rating", by="bank_name")

plt.title("Rating Distribution per Bank")
plt.suptitle("")

plt.show()

from collections import Counter

all_words = " ".join(df["review_text"].dropna()).lower().split()

common_words = Counter(all_words).most_common(10)

words, counts = zip(*common_words)

plt.barh(words, counts)

plt.title("Top Words in Reviews")

plt.show()



df["bank_name"].value_counts().plot(kind="bar")

plt.title("Number of Reviews per Bank")

plt.show() 

