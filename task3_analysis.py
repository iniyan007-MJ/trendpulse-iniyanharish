import pandas as pd
import numpy as np

data = pd.read_csv("data/trends_clean.csv")

print(data.head())
print("Shape:", data.shape)

# overall stats
avg_score = data["score"].mean()
avg_comments = data["num_comments"].mean()

print("Avg score:", avg_score)
print("Avg comments:", avg_comments)

scores = data["score"].to_numpy()

print("\nStats:")
print("Mean:", np.mean(scores))
print("Median:", np.median(scores))
print("Std:", np.std(scores))
print("Max:", scores.max())
print("Min:", scores.min())

# category dominance
cat = data["category"].value_counts()
print("\nTop category:", cat.idxmax())

# most comments
idx = data["num_comments"].idxmax()
row = data.loc[idx]
print("\nTop discussion:")
print(row["title"], row["num_comments"])

# new cols
data["engagement"] = data["num_comments"] / (data["score"] + 1)
data["is_popular"] = data["score"] > avg_score

data.to_csv("data/trends_analysed.csv", index=False)

print("Analysis saved")