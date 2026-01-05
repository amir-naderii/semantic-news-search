from abc import ABC, abstractmethod
import requests
import math
import traceback
import os

class DataIngestor(ABC):

    @abstractmethod
    def fetch_data(self, limit: int):
        pass

class HackerNewsIngestor(DataIngestor):
    def __init__(self):
        self.base_url = 'https://hacker-news.firebaseio.com/v0/'

    def fetch_data(self, limit=500):
        BATCH_SIZE = 100
        print(f"getting top {limit} stories (Batch Size: {BATCH_SIZE})")

        response = requests.get(f"{self.base_url}/topstories.json")
        all_ids = response.json()[:limit]
        
        all_stories_collected = []
        total_batches = math.ceil(len(all_ids) / BATCH_SIZE)

        for i in range(0, len(all_ids), BATCH_SIZE):
            current_batch_num = (i // BATCH_SIZE) + 1
            print(f"Processing Batch {current_batch_num}/{total_batches}")
            
            batch_ids = all_ids[i : i + BATCH_SIZE]
            
            raw_items = []
            titles_to_vectorize = []
            
            for hn_id in batch_ids:
                try:
                    item = requests.get(f"{self.base_url}/item/{hn_id}.json", timeout=2).json()
                    if item and 'title' in item:
                        raw_items.append(item)
                        titles_to_vectorize.append(item['title'])
                except:
                    continue

            if not raw_items: continue

            vectors = []
            base_url = os.getenv("API_ENDPOINT", "http://api:8000")
            try:
                api_res = requests.post(
                    f"{base_url}/vectorize_batch", 
                    json={"texts": titles_to_vectorize},
                    timeout=30
                )
                if api_res.status_code == 200:
                    vectors = api_res.json()['vectors']
                else:
                    vectors = [None] * len(raw_items)
            except Exception:
                traceback.print_exc() 
                print(f"Response content was: {api_res.text}") 
                vectors = [None] * len(raw_items)
            # 3. Format for Spark
            for idx, item in enumerate(raw_items):
                vector_str = str(vectors[idx]) if vectors[idx] else None
                
                all_stories_collected.append({
                    'id': item.get('id'),
                    'title': item.get('title'),
                    'url': item.get('url'),
                    'score': item.get('score'),
                    'author': item.get('by', 'unknown'),
                    'time': item.get('time'),
                    'embedding': vector_str 
                })

        print(f"got {len(all_stories_collected)} stories.")
        return all_stories_collected
