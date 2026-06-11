# Task 3: PostgreSQL Data Storage

## Overview
This task stores cleaned bank review data into a PostgreSQL database.

## Database
- Name: bank_reviews
- Tables:
  - banks (bank_id, bank_name, app_name)
  - reviews (review_id, bank_id, review_text, rating, review_date, sentiment_label, sentiment_score, identified_theme, source)

## Data Insertion
Data was inserted using Python script:
scripts/insert_reviews.py

## Verification Queries
- Count reviews per bank
- Average rating per bank
- Null value checks

## Status
Task 3 completed successfully with data stored and verified in PostgreSQL.