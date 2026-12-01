from elasticsearch import Elasticsearch
from datetime import datetime, timedelta
import json

# Configure Elasticsearch connection
es = Elasticsearch(['http://elasticsearch:9200'])

def fetch_error_logs(index='vector-*', minutes=15):
    # Calculate time range
    end_time = datetime.utcnow()
    start_time = end_time - timedelta(minutes=minutes)
    
    # Elasticsearch query
    query = {
        "query": {
            "bool": {
                "must": [
                    {"match_phrase": {"message": "error"}},
                    {"range": {"timestamp": {"gte": start_time.isoformat(), "lte": end_time.isoformat()}}}
                ]
            }
        }
    }
    
    # Execute search
    response = es.search(index=index, body=query, size=100)
    
    # Format and return logs
    hits = response['hits']['hits']
    logs = [hit['_source'] for hit in hits]
    
    return logs

if __name__ == "__main__":
    print(f"Fetching error logs from the last 15 minutes...")
    error_logs = fetch_error_logs()
    
    if not error_logs:
        print("No error logs found.")
    else:
        print(f"Found {len(error_logs)} error logs:")
        for log in error_logs:
            print(f"[{log.get('timestamp')}] {log.get('message')}")
