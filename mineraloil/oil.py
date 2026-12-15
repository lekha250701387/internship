
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import LinearRegression

sns.set_theme(style="whitegrid")

# MINERAL OIL DATA (2015-2026)

year = np.arange(2015, 2027)

market = [4.8, 4.9, 5.0, 5.2, 5.3, 5.1,
          5.5, 5.8, 6.0, 6.3, 6.65, 6.9]

production = [72, 73, 74, 75, 76, 73,
              78, 80, 82, 84, 86, 88]

demand = [70, 71, 72, 74, 75, 72,
          77, 79, 81, 83, 85, 87]

price = [850, 870, 890, 910, 930, 900,
         950, 980, 1010, 1040, 1070, 1100]

imports = [18, 19, 20, 21, 22, 20,
           23, 24, 25, 26, 27, 28]

exports = [15, 15, 16, 17, 17, 16,
           18, 19, 20, 21, 22, 23]

automotive = [22, 23, 23, 24, 24, 23,
              25, 26, 27, 28, 29, 30]

industrial = [25, 25, 26, 27, 27, 26,
              28, 29, 30, 31, 32, 33]

pharma = [8, 8.2, 8.4, 8.7, 9, 9.1,
          9.5, 9.8, 10.1, 10.5, 10.9, 11.2]

cosmetics = [6, 6.2, 6.4, 6.7, 7, 7.1,
             7.5, 7.8, 8.1, 8.5, 8.9, 9.2]

# CREATE DATAFRAME

df = pd.DataFrame({
    "Year": year,
    "Market": market,
    "Production": production,
    "Demand": demand,
    "Price": price,
    "Imports": imports,
    "Exports": exports,
    "Automotive": automotive,
    "Industrial": industrial,
    "Pharma": pharma,
    "Cosmetics": cosmetics
})

# 2026 MARKET PREDICTION
# Train only with 2015-2025 data

train = df[df["Year"] <= 2025]

model = LinearRegression()

model.fit(train[["Year"]], train["Market"])

prediction = model.predict(
    pd.DataFrame({"Year": [2026]})
)[0]

future_year = np.arange(2026, 2031)

future_prediction = model.predict(
    pd.DataFrame({"Year": future_year})
)

# CHART FUNCTIONS

def line(x, y):
    plt.plot(x, y, marker="o")

def bar(x, y):
    plt.bar(x, y)

def scatter(x, y):
    plt.scatter(x, y)

def hist(x):
    sns.histplot(x, color="steelblue")

def box(x):
    sns.boxplot(y=x, color="skyblue")

def reg(x, y):
    sns.regplot(x=x, y=y, color="blue")

# 50 CHARTS

charts = [

# 1
("Mineral Oil Market Growth",
 lambda: line(year, market)),

# 2
("Mineral Oil Production",
 lambda: bar(year, production)),

# 3
("Mineral Oil Demand",
 lambda: line(year, demand)),

# 4
("Mineral Oil Price Trend",
 lambda: line(year, price)),

# 5
("Mineral Oil Imports",
 lambda: bar(year, imports)),

# 6
("Mineral Oil Exports",
 lambda: bar(year, exports)),

# 7
("Production vs Demand",
 lambda: scatter(production, demand)),

# 8
("Automotive Sector Usage",
 lambda: line(year, automotive)),

# 9
("Industrial Sector Usage",
 lambda: line(year, industrial)),

# 10
("Pharmaceutical Usage",
 lambda: line(year, pharma)),

# 11
("Cosmetics Usage",
 lambda: line(year, cosmetics)),

# 12
("Market Size Distribution",
 lambda: hist(market)),

# 13
("Price Distribution",
 lambda: hist(price)),

# 14
("Production Distribution",
 lambda: hist(production)),

# 15
("Demand Distribution",
 lambda: hist(demand)),

# 16
("Market Size Box Plot",
 lambda: box(market)),

# 17
("Price Box Plot",
 lambda: box(price)),

# 18
("Production Box Plot",
 lambda: box(production)),

# 19
("Demand Box Plot",
 lambda: box(demand)),

# 20
("Market Size Regression",
 lambda: reg(year, market)),

# 21
("Demand Regression",
 lambda: reg(year, demand)),

# 22
("Production Regression",
 lambda: reg(year, production)),

# 23
("Price Regression",
 lambda: reg(year, price)),

# 24
("Price vs Demand",
 lambda: scatter(price, demand)),

# 25
("Price vs Production",
 lambda: scatter(price, production)),

# 26
("Imports vs Exports",
 lambda: scatter(imports, exports)),

# 27
("Mineral Oil Correlation Heatmap",
 lambda: sns.heatmap(
     df.drop(columns="Year").corr(),
     annot=True,
     cmap="coolwarm"
 )),

# 28
("Sector Usage Comparison",
 lambda: bar(
     ["Automotive", "Industrial", "Pharma", "Cosmetics"],
     [np.mean(automotive), np.mean(industrial),
      np.mean(pharma), np.mean(cosmetics)]
 )),

# 29
("Average Imports and Exports",
 lambda: bar(
     ["Imports", "Exports"],
     [np.mean(imports), np.mean(exports)]
 )),

# 30
("Average Production and Demand",
 lambda: bar(
     ["Production", "Demand"],
     [np.mean(production), np.mean(demand)]
 )),

# 31
("Production Demand Difference",
 lambda: line(
     year,
     np.array(production)-np.array(demand)
 )),

# 32
("Net Import Trend",
 lambda: line(
     year,
     np.array(imports)-np.array(exports)
 )),

# 33
("Annual Market Growth",
 lambda: line(
     year[1:],
     np.diff(market)/np.array(market[:-1])*100
 )),

# 34
("Annual Demand Growth",
 lambda: line(
     year[1:],
     np.diff(demand)/np.array(demand[:-1])*100
 )),

# 35
("Annual Production Growth",
 lambda: line(
     year[1:],
     np.diff(production)/np.array(production[:-1])*100
 )),

# 36
("Annual Price Growth",
 lambda: line(
     year[1:],
     np.diff(price)/np.array(price[:-1])*100
 )),

# 37
("Market Area Chart",
 lambda: plt.fill_between(year, market, alpha=0.5)),

# 38
("Demand Area Chart",
 lambda: plt.fill_between(year, demand, alpha=0.5)),

# 39
("Production Area Chart",
 lambda: plt.fill_between(year, production, alpha=0.5)),

# 40
("Sector Distribution",
 lambda: plt.pie(
     [np.mean(automotive), np.mean(industrial),
      np.mean(pharma), np.mean(cosmetics)],
     labels=["Automotive", "Industrial",
             "Pharmaceutical", "Cosmetics"],
     autopct="%1.1f%%"
 )),

# 41
("Mineral Oil Market Forecast 2026-2030",
 lambda: line(future_year, future_prediction)),

# 42
("2025 vs 2026 Market Prediction",
 lambda: bar(
     ["2025", "2026"],
     [market[-2], prediction]
 )),

# 43
("Future Market Growth",
 lambda: line(future_year, future_prediction)),

# 44
("Historical and Predicted Market",
 lambda: scatter(
     list(year)+[2026],
     list(market)+[prediction]
 )),

# 45
("Demand Prediction 2026",
 lambda: bar(
     ["2025", "2026"],
     [demand[-2], demand[-1]]
 )),

# 46
("Production Prediction 2026",
 lambda: bar(
     ["2025", "2026"],
     [production[-2], production[-1]]
 )),

# 47
("Price Prediction 2026",
 lambda: bar(
     ["2025", "2026"],
     [price[-2], price[-1]]
 )),

# 48
("Production vs Market Size",
 lambda: reg(production, market)),

# 49
("Demand vs Market Size",
 lambda: reg(demand, market)),

# 50
("Final Mineral Oil Prediction 2026",
 lambda: line(
     [2025, 2026],
     [market[-2], prediction]
 ))

]

# DISPLAY 50 SEPARATE CHARTS

for i, (title, function) in enumerate(charts, 1):

    plt.figure(figsize=(8, 5))

    function()

    plt.title(str(i) + ". " + title)
    plt.xlabel("Year")
    plt.ylabel("Value")

    plt.tight_layout()
    plt.show()

# FINAL RESULT

print("MINERAL OIL MARKET PREDICTION 2026")
print("-----------------------------------")

print("Predicted Market Size:",
      round(prediction, 2), "USD Billion")

print("Total Charts Generated:", len(charts))

print("-----------------------------------")
