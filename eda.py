import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("walmart.csv")

print(df.head())
print(df.info())
print(df.isnull().sum())

df = df.dropna()

print(df.describe())

store_sales = df.groupby("Store")["Weekly_Sales"].sum()
print(store_sales)

store_sales.plot(kind="bar")
plt.title("Total Sales by Store")
plt.xlabel("Store")
plt.ylabel("Weekly Sales")
plt.show()

df["Date"] = pd.to_datetime(df["Date"], dayfirst=True)
df["Month"] = df["Date"].dt.month
df["Year"] = df["Date"].dt.year

monthly_sales = df.groupby("Month")["Weekly_Sales"].sum()
print(monthly_sales)

monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Weekly Sales")
plt.show()

yearly_sales = df.groupby("Year")["Weekly_Sales"].sum()
print(yearly_sales)

yearly_sales.plot(kind="bar")
plt.title("Yearly Sales")
plt.xlabel("Year")
plt.ylabel("Weekly Sales")
plt.show()

holiday_sales = df.groupby("Holiday_Flag")["Weekly_Sales"].mean()
print(holiday_sales)

holiday_sales.plot(kind="bar")
plt.title("Holiday vs Non-Holiday Sales")
plt.xlabel("Holiday Flag (0 = No, 1 = Yes)")
plt.ylabel("Average Weekly Sales")
plt.show()

sns.scatterplot(x="Temperature", y="Weekly_Sales", data=df)
plt.title("Temperature vs Weekly Sales")
plt.show()

sns.scatterplot(x="Fuel_Price", y="Weekly_Sales", data=df)
plt.title("Fuel Price vs Weekly Sales")
plt.show()

sns.scatterplot(x="Unemployment", y="Weekly_Sales", data=df)
plt.title("Unemployment vs Weekly Sales")
plt.show()
print("ALL GRAPHS COMPLETED")