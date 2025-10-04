import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('Task1.csv')

# Remove all non-numeric characters except decimal point
df["Unit_Price"] = df["Unit_Price"].str.replace(r'[$,\s]', '', regex=True).astype(float).astype(int)
df["Revenue"] = df["Revenue"].str.replace(r'[$,\s]', '', regex=True).astype(float).astype(int)

date = df["Date"].to_numpy()
region = df["Region"].to_numpy()
product = df["Product"].to_numpy()
unit_sold = df["Units_Sold"].to_numpy()
unit_price = df["Unit_Price"].to_numpy()
revenue = df["Revenue"].to_numpy()
#answer 1
print("\n Unit_Sold")
print("Mean unit_sold:", np.mean(unit_sold))
print("Median unit_sold:", np.median(unit_sold))
print("Std Dev unit_sold:", np.std(unit_sold))

#answer 2
print("\n Conditional Revenue")
print("Revenue over 4000:", revenue[revenue > 4000])

#answer 3
print("\n Total Revenue by Region")
regions = np.unique(region)
for reg in regions:
    total_revenue = np.sum(revenue[region == reg])
    print(f"Total revenue in {reg}: {total_revenue}")

#answer 4
print("\n Top 5 transactions by Revenue")
top_5_indices = np.argsort(revenue)[-5:]
for i in top_5_indices:
    print(f"Transaction {i}: Revenue = {revenue[i]}, Region = {region[i]}, Product = {product[i]}")

#answer 5 a
print("\n Total number of unit sold")
total_units_sold = np.sum(unit_sold)
print("Total units sold:", total_units_sold)    

#answer 5 b
print("\n Total revenue generated")
total_revenue_generated = np.sum(revenue)
print("Total revenue generated:", total_revenue_generated)

#answer 6
products = np.unique(product)
for prod in products:
    plt.bar(prod, np.sum(revenue[product == prod]))
plt.xlabel('Products')
plt.ylabel('Total Revenue')
plt.show()

#answer 7
dates = np.unique(date)
for d in dates:
    plt.plot(d, np.sum(revenue[date == d]), marker='o')
plt.xlabel('Date')
plt.ylabel('Total Revenue')
plt.show()