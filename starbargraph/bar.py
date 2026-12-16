import matplotlib.pyplot as plt
import numpy as np

products = ["Laptop", "Mobile", "Tablet", "Headphones", "Watch"]
sales = [50, 80, 40, 60, 30]

plt.figure(figsize=(12, 6))

for i in range(len(products)):
    x = np.arange(5, sales[i] + 1, 5)
    y = [i] * len(x)

    plt.scatter(x, y, marker="*", s=180, color="blue")

    plt.text(sales[i] + 2, i, str(sales[i]),
             fontsize=11, va="center")

plt.yticks(range(len(products)), products)

plt.xlabel("Number of Sales", fontsize=12)
plt.ylabel("Products", fontsize=12)

plt.title("SALES VS PRODUCT - STAR BAR GRAPH",
          fontsize=16, fontweight="bold")

plt.xlim(0, 95)
plt.ylim(-0.5, 4.5)

plt.gca().invert_yaxis()

plt.xticks(range(0, 101, 10))
plt.grid(axis="x", linestyle="--", alpha=0.4)

plt.tight_layout()
plt.show()