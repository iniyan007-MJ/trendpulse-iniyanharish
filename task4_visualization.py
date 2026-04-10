import pandas as pd
import matplotlib.pyplot as plt
import os

df = pd.read_csv("data/trends_analysed.csv")

os.makedirs("outputs", exist_ok=True)

# chart 1
top = df.sort_values("score", ascending=False).head(10)
titles = [x[:50] for x in top["title"]]

plt.figure()
plt.barh(titles, top["score"])
plt.title("Top Stories")
plt.xlabel("Score")
plt.savefig("outputs/chart1_top_stories.png")

# chart 2
counts = df["category"].value_counts()

plt.figure()
plt.bar(counts.index, counts.values)
plt.title("Category Count")
plt.savefig("outputs/chart2_categories.png")

# chart 3
p = df[df["is_popular"]]
npop = df[~df["is_popular"]]

plt.figure()
plt.scatter(p["score"], p["num_comments"], label="Popular")
plt.scatter(npop["score"], npop["num_comments"], label="Others")

plt.legend()
plt.title("Score vs Comments")
plt.savefig("outputs/chart3_scatter.png")

# dashboard
fig, ax = plt.subplots(1,3, figsize=(15,5))

ax[0].barh(titles, top["score"])
ax[1].bar(counts.index, counts.values)
ax[2].scatter(df["score"], df["num_comments"])

fig.suptitle("TrendPulse Dashboard")

plt.savefig("outputs/dashboard.png")