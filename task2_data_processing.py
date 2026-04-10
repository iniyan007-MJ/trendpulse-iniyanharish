import pandas as pd
import os

# load latest json
files = [f for f in os.listdir("data") if f.endswith(".json")]
files.sort()
path = "data/" + files[-1]

data = pd.read_json(path)

print("Initial rows:", len(data))

# duplicates
before = len(data)
data = data.drop_duplicates("post_id")
print("Duplicates removed:", before - len(data))

# null removal
before = len(data)
data = data.dropna(subset=["post_id","title","score"])
print("Null rows removed:", before - len(data))

# type fix
data["score"] = data["score"].astype(int)
data["num_comments"] = data["num_comments"].astype(int)

# filter
before = len(data)
data = data[data["score"] >= 5]
print("Low score removed:", before - len(data))

# trim text
data["title"] = data["title"].str.strip()

# save
csv_path = "data/trends_clean.csv"
data.to_csv(csv_path, index=False)

print("Saved:", csv_path)
print("\nCategory split:\n", data["category"].value_counts())