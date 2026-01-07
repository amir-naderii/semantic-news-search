import psycopg2
import os
from typing import List, Dict


DB_HOST = os.getenv("DB_HOST") 
DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")
DB_NAME = os.getenv("DB_NAME")

def get_db_connection():
    return psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASS
    )

def fetch_stories(limit=100) -> List[Dict]:
    
    conn = get_db_connection()
    cur = conn.cursor()
    
    query = """
    SELECT id, title, url, author, score 
    FROM hacker_news_stories 
    ORDER BY score DESC 
    LIMIT %s;
    """
    
    cur.execute(query, (limit,))
    rows = cur.fetchall()
    
    conn.close()
    
    stories = []
    for row in rows:
        stories.append({
            "id": row[0],
            "title": row[1],
            "url": row[2],
            "author": row[3],
            "score": row[4]
        })
    return stories

def save_vector_embedding(story_id: int, vector: list):

    conn = get_db_connection()
    cur = conn.cursor()
    
    try:
        query = """
        UPDATE hacker_news_stories
        SET embedding = %s
        WHERE id = %s;
        """
        cur.execute(query, (vector, story_id))
        conn.commit()
    except Exception as e:
        print(f"Error saving vector: {e}")
        conn.rollback()
    finally:
        conn.close()

def search_similar_stories(query_vector: list, limit=5):
    conn = get_db_connection()
    cur = conn.cursor()
    
    sql = """
    SELECT id, title, url, author, score, 
           1 - (embedding <=> %s::vector) as similarity
    FROM hacker_news_stories
    WHERE embedding IS NOT NULL
    ORDER BY embedding <=> %s::vector
    LIMIT %s;
    """
    
    cur.execute(sql, (query_vector, query_vector, limit))
    rows = cur.fetchall()
    conn.close()
    
    results = []
    for row in rows:
        results.append({
            "id": row[0],
            "title": row[1],
            "url": row[2],
            "author": row[3],
            "score": row[4],
            "similarity": float(row[5]) # Convert to standard float for JSON
        })
    return results
