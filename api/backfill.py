import sys
import os
import psycopg2

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.model import model_service
from app.database import get_db_connection

def backfill_vectors():
    conn = get_db_connection()
    cur = conn.cursor()

    print("Connected to DB. Fetching stories without embeddings")
    
    cur.execute("SELECT id, title FROM hacker_news_stories WHERE embedding IS NULL;")
    rows = cur.fetchall()

    if not rows:
        print("No empty rows found. Database is fully vectorized!")
        return

    print(f"Found {len(rows)} stories to process")

    for i, row in enumerate(rows):
        story_id = row[0]
        title = row[1]
        
        vector = model_service.generate_embedding(title)
        

        cur.execute(
            "UPDATE hacker_news_stories SET embedding = %s WHERE id = %s",
            (vector, story_id)
        )
        
        if (i + 1) % 10 == 0:
            print(f"   Processed {i + 1}/{len(rows)}")

    conn.commit()
    conn.close()
    print("All stories are now searchable.")

if __name__ == "__main__":
    backfill_vectors()