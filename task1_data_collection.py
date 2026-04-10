import requests
import json
import time
from datetime import datetime
import os

HEADERS = {"User-Agent": "TrendPulse/1.0"}

# keywords mapping
KEYWORDS = {
    "technology": ["ai","software","tech","code","computer","data","cloud","api","gpu","llm"],
    "worldnews": ["war","government","country","president","election","climate","attack","global"],
    "sports": ["nfl","nba","fifa","sport","game","team","player","league","championship"],
    "science": ["research","study","space","physics","biology","discovery","nasa","genome"],
    "entertainment": ["movie","film","music","netflix","game","book","show","award","streaming"]
}

def detect_category(title):
    t = title.lower()
    for cat in KEYWORDS:
        for word in KEYWORDS[cat]:
            if word in t:
                return cat
    return None

def fetch_json(url):
    try:
        r = requests.get(url, headers=HEADERS)
        return r.json()
    except:
        print("API error:", url)
        return None

# get IDs
ids = fetch_json("https://hacker-news.firebaseio.com/v0/topstories.json")
ids = ids[:500] if ids else []

results = []
limit = {k:0 for k in KEYWORDS}

for cid in KEYWORDS:
    print(f"Collecting {cid}...")

    for i in ids:
        if limit[cid] == 25:
            break

        data = fetch_json(f"https://hacker-news.firebaseio.com/v0/item/{i}.json")

        if not data or "title" not in data:
            continue

        cat = detect_category(data["title"])

        if cat == cid:
            results.append({
                "post_id": data.get("id"),
                "title": data.get("title"),
                "category": cat,
                "score": data.get("score", 0),
                "num_comments": data.get("descendants", 0),
                "author": data.get("by"),
                "collected_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            })
            limit[cid] += 1

    time.sleep(2)

# save
os.makedirs("data", exist_ok=True)

file_name = f"data/trends_{datetime.now().strftime('%Y%m%d')}.json"

with open(file_name, "w") as f:
    json.dump(results, f, indent=2)

print("Done. Total:", len(results))