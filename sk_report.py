import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

rows = []
with open("summary.tsv", encoding="utf-8") as f:
    for line in f:
        key, value = line.strip().split("\t")
        group, name = key.split(":", 1)
        rows.append((group, name, int(value)))
df = pd.DataFrame(rows, columns=["group", "name", "value"])
pick = lambda g: df[df.group == g].set_index("name")["value"]

stores = pick("store").sort_values(ascending=False)
units = pick("units").sort_values(ascending=False)
cats = pick("category").sort_values(ascending=False)
days = pick("day").sort_index()
slots = pick("slot").sort_index()

def save(name):
    plt.tight_layout()
    plt.savefig(name, dpi=150)
    plt.close()

plt.figure(figsize=(9, 4.5))
stores.head(10)[::-1].div(1e5).plot.barh(color="#5B3E96")
plt.title("Ten highest-earning stores"); plt.xlabel("Revenue (INR lakh)"); plt.ylabel("")
save("fig1.png")

plt.figure(figsize=(9, 4.5))
units.head(10)[::-1].plot.barh(color="#0F8B8D")
plt.title("Ten most-sold items"); plt.xlabel("Units"); plt.ylabel("")
save("fig2.png")

plt.figure(figsize=(7, 4.5))
plt.pie(cats, startangle=90, wedgeprops={"width": 0.45})
plt.legend([f"{n} ({v / cats.sum():.1%})" for n, v in cats.items()],
           loc="center left", bbox_to_anchor=(1, 0.5))
plt.title("Revenue share by category")
save("fig3.png")

plt.figure(figsize=(9, 4))
(slots / 1e7).plot.bar(color="#D1495B", rot=0)
plt.title("Revenue by four-hour slot"); plt.ylabel("INR crore"); plt.xlabel("")
save("fig4.png")

plt.figure(figsize=(9, 4))
plt.plot([d[5:] for d in days.index], days.values / 1e7, marker="s", color="#2E4057")
plt.title("Daily revenue trend"); plt.ylabel("INR crore"); plt.ylim(0)
save("fig5.png")

change = days.pct_change() * 100
for day, pct in change[change <= -8].items():
    print(f"ALERT {day}: down {abs(pct):.2f}%")
print("Total revenue:", pick("all")["revenue"])
