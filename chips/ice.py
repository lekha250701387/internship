import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import numpy as np

sns.set_theme(style="whitegrid")

months = ['Jan','Feb','Mar','Apr','May','Jun',
          'Jul','Aug','Sep','Oct','Nov','Dec']

sales = [12,14,19,28,38,46,52,49,36,24,16,13]

df = pd.DataFrame({
    'Month': months,
    'Sales': sales
})

# 1. Bar Chart
plt.figure()
plt.bar(months, sales)
plt.title("Bar Chart")
plt.show()

# 2. Horizontal Bar Chart
plt.figure()
plt.barh(months, sales)
plt.title("Horizontal Bar Chart")
plt.show()

# 3. Line Chart
plt.figure()
plt.plot(months, sales, marker='o')
plt.title("Line Chart")
plt.show()

# 4. Pie Chart
plt.figure()
plt.pie(sales, labels=months, autopct='%1.1f%%')
plt.title("Pie Chart")
plt.show()

# 5. Scatter Plot
plt.figure()
plt.scatter(months, sales)
plt.title("Scatter Plot")
plt.show()

# 6. Histogram
plt.figure()
plt.hist(sales, bins=5)
plt.title("Histogram")
plt.show()

# 7. Area Chart
plt.figure()
plt.fill_between(months, sales)
plt.title("Area Chart")
plt.show()

# 8. Step Chart
plt.figure()
plt.step(months, sales)
plt.title("Step Chart")
plt.show()

# 9. Stem Plot
plt.figure()
plt.stem(sales)
plt.title("Stem Plot")
plt.show()

# 10. Stack Plot
plt.figure()
plt.stackplot(months, sales)
plt.title("Stack Plot")
plt.show()

# 11. Box Plot
plt.figure()
plt.boxplot(sales)
plt.title("Box Plot")
plt.show()

# 12. Violin Plot
plt.figure()
sns.violinplot(y=sales)
plt.title("Violin Plot")
plt.show()

# 13. Strip Plot
plt.figure()
sns.stripplot(y=sales)
plt.title("Strip Plot")
plt.show()

# 14. Swarm Plot
plt.figure()
sns.swarmplot(y=sales)
plt.title("Swarm Plot")
plt.show()

# 15. Count Plot
plt.figure()
sns.countplot(x=['A','B','A','C','B','A','C','A'])
plt.title("Count Plot")
plt.show()

# 16. Heatmap
plt.figure()
sns.heatmap([sales], annot=True)
plt.title("Heatmap")
plt.show()

# 17. Regression Plot
plt.figure()
sns.regplot(x=np.arange(12), y=sales)
plt.title("Regression Plot")
plt.show()

# 18. Joint Plot
sns.jointplot(x=np.arange(12), y=sales, kind="scatter")
plt.show()

# 19. Pair Plot
pair_df = pd.DataFrame({
    'Sales': sales,
    'Month_Number': range(1,13),
    'Double_Sales': [x*2 for x in sales]
})
sns.pairplot(pair_df)
plt.show()

# 20. KDE Plot
plt.figure()
sns.kdeplot(x=sales, fill=True)
plt.title("KDE Plot")
plt.show()

# 21. Bar Plot with Seaborn
plt.figure()
sns.barplot(x='Month', y='Sales', data=df)
plt.title("Seaborn Bar Plot")
plt.show()

# 22. Line Plot with Seaborn
plt.figure()
sns.lineplot(x='Month', y='Sales', data=df)
plt.title("Seaborn Line Plot")
plt.show()

# 23. Point Plot
plt.figure()
sns.pointplot(x='Month', y='Sales', data=df)
plt.title("Point Plot")
plt.show()

# 24. Lollipop Chart
plt.figure()
plt.stem(range(12), sales)
plt.xticks(range(12), months)
plt.title("Lollipop Chart")
plt.show()

# 25. Polar Plot
plt.figure()
angles = np.linspace(0, 2*np.pi, 12)
plt.polar(angles, sales)
plt.title("Polar Plot")
plt.show()

# 26. Donut Chart
plt.figure()
plt.pie(sales, labels=months, wedgeprops={'width':0.4})
plt.title("Donut Chart")
plt.show()

# 27. Bubble Chart
plt.figure()
plt.scatter(range(12), sales, s=np.array(sales)*20)
plt.title("Bubble Chart")
plt.show()

# 28. Error Bar Chart
plt.figure()
plt.errorbar(months, sales, yerr=3, marker='o')
plt.title("Error Bar Chart")
plt.show()

# 29. Stacked Bar Chart
plt.figure()
plt.bar(months, sales)
plt.bar(months, np.array(sales)/2, bottom=sales)
plt.title("Stacked Bar Chart")
plt.show()

# 30. Grouped Bar Chart
plt.figure()
x = np.arange(12)
plt.bar(x-0.2, sales, width=0.4, label="2025")
plt.bar(x+0.2, np.array(sales)*1.2, width=0.4, label="2026")
plt.xticks(x, months)
plt.legend()
plt.title("Grouped Bar Chart")
plt.show()

# 31. Step Area Chart
plt.figure()
plt.fill_between(range(12), sales, step="pre")
plt.title("Step Area Chart")
plt.show()

# 32. Hexbin Plot
plt.figure()
plt.hexbin(range(12), sales, gridsize=8)
plt.title("Hexbin Plot")
plt.show()

# 33. 2D Histogram
plt.figure()
plt.hist2d(range(12), sales, bins=5)
plt.colorbar()
plt.title("2D Histogram")
plt.show()

# 34. ECDF Plot
plt.figure()
sns.ecdfplot(x=sales)
plt.title("ECDF Plot")
plt.show()

# 35. Rug Plot
plt.figure()
sns.rugplot(x=sales)
plt.title("Rug Plot")
plt.show()

# 36. Residual Plot
plt.figure()
sns.residplot(x=np.arange(12), y=sales)
plt.title("Residual Plot")
plt.show()

# 37. Categorical Scatter Plot
plt.figure()
sns.swarmplot(x=['A','B','C','A','B','C',
                 'A','B','C','A','B','C'], y=sales)
plt.title("Categorical Scatter Plot")
plt.show()

# 38. Boxen Plot
plt.figure()
sns.boxenplot(y=sales)
plt.title("Boxen Plot")
plt.show()

# 39. Clustermap
cluster_df = pd.DataFrame({
    'Sales': sales,
    'Double': np.array(sales)*2
})
sns.clustermap(cluster_df)
plt.show()

# 40. Correlation Heatmap
plt.figure()
sns.heatmap(pair_df.corr(), annot=True)
plt.title("Correlation Heatmap")
plt.show()

# 41. Radar Chart
plt.figure()
angles = np.linspace(0, 2*np.pi, 12, endpoint=False)
angles = np.append(angles, angles[0])
values = sales + [sales[0]]
ax = plt.subplot(111, polar=True)
ax.plot(angles, values)
ax.fill(angles, values, alpha=0.2)
plt.title("Radar Chart")
plt.show()

# 42. Waterfall Chart
plt.figure()
changes = [12,2,5,9,10,8,6,-3,-13,-12,-8,-3]
cumulative = np.cumsum(changes)
plt.bar(months, changes, bottom=cumulative-changes)
plt.title("Waterfall Chart")
plt.show()

# 43. Funnel Chart
plt.figure()
stages = ['Visitors','Interested','Orders','Payments']
values = [1000,750,500,250]
plt.barh(stages, values)
plt.title("Funnel Chart")
plt.show()

# 44. Pareto Chart
plt.figure()
sorted_sales = sorted(sales, reverse=True)
plt.bar(range(12), sorted_sales)
plt.plot(range(12), np.cumsum(sorted_sales)/sum(sales)*100,
         marker='o')
plt.title("Pareto Chart")
plt.show()

# 45. Calendar-style Heatmap
plt.figure()
sns.heatmap(np.array(sales).reshape(3,4), annot=True)
plt.title("Calendar Heatmap")
plt.show()

# 46. 3D Scatter Plot
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.scatter(range(12), sales, np.array(sales)*2)
ax.set_title("3D Scatter Plot")
plt.show()

# 47. 3D Line Plot
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.plot(range(12), sales, np.array(sales)*2)
ax.set_title("3D Line Plot")
plt.show()

# 48. 3D Surface Plot
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
X, Y = np.meshgrid(range(5), range(5))
Z = X**2 + Y**2
ax.plot_surface(X, Y, Z)
ax.set_title("3D Surface Plot")
plt.show()

# 49. 3D Bar Chart
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.bar3d(range(5), np.zeros(5), np.zeros(5),
         0.5, 0.5, [10,20,30,40,50])
ax.set_title("3D Bar Chart")
plt.show()

# 50. Contour Plot
plt.figure()
X, Y = np.meshgrid(range(10), range(10))
Z = X**2 + Y**2
plt.contourf(X, Y, Z)
plt.colorbar()
plt.title("Contour Plot")
plt.show()