import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("walmart.csv")

# ── Basic Info ────────────────────────────────────────────────────
print(df.head())
print(df.info())
print(df.isnull().sum())
df = df.dropna()
print(df.describe())

# ── Sales by Store ────────────────────────────────────────────────
store_sales = df.groupby("Store")["Weekly_Sales"].sum()
store_sales.plot(kind="bar", figsize=(14, 5), color="steelblue")
plt.title("Total Sales by Store")
plt.xlabel("Store")
plt.ylabel("Weekly Sales")
plt.tight_layout()
plt.savefig("sales_by_store.png", dpi=150)
plt.show()

# ── Time Analysis ─────────────────────────────────────────────────
df["Date"] = pd.to_datetime(df["Date"], dayfirst=True)
df["Month"] = df["Date"].dt.month
df["Year"] = df["Date"].dt.year

monthly_sales = df.groupby("Month")["Weekly_Sales"].sum()
monthly_sales.plot(kind="line", marker="o", color="green", figsize=(10, 5))
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Weekly Sales")
plt.tight_layout()
plt.savefig("monthly_sales.png", dpi=150)
plt.show()

yearly_sales = df.groupby("Year")["Weekly_Sales"].sum()
yearly_sales.plot(kind="bar", color="coral", figsize=(7, 5))
plt.title("Yearly Sales")
plt.xlabel("Year")
plt.ylabel("Weekly Sales")
plt.tight_layout()
plt.savefig("yearly_sales.png", dpi=150)
plt.show()

# ── Holiday Impact ────────────────────────────────────────────────
holiday_sales = df.groupby("Holiday_Flag")["Weekly_Sales"].mean()
holiday_sales.plot(kind="bar", color=["skyblue", "orange"], figsize=(6, 5))
plt.title("Holiday vs Non-Holiday Sales")
plt.xlabel("Holiday Flag (0 = No, 1 = Yes)")
plt.ylabel("Average Weekly Sales")
plt.tight_layout()
plt.savefig("holiday_sales.png", dpi=150)
plt.show()

# ── Scatter Plots ─────────────────────────────────────────────────
fig, axes = plt.subplots(1, 3, figsize=(16, 5))

sns.scatterplot(x="Temperature", y="Weekly_Sales", data=df, ax=axes[0], color="tomato")
axes[0].set_title("Temperature vs Weekly Sales")

sns.scatterplot(x="Fuel_Price", y="Weekly_Sales", data=df, ax=axes[1], color="purple")
axes[1].set_title("Fuel Price vs Weekly Sales")

sns.scatterplot(x="Unemployment", y="Weekly_Sales", data=df, ax=axes[2], color="teal")
axes[2].set_title("Unemployment vs Weekly Sales")

plt.tight_layout()
plt.savefig("scatter_plots.png", dpi=150)
plt.show()

# ── Correlation Heatmap (NEW) ─────────────────────────────────────
plt.figure(figsize=(9, 6))
numeric_df = df[["Weekly_Sales", "Temperature", "Fuel_Price",
                  "CPI", "Unemployment", "Holiday_Flag"]]
corr = numeric_df.corr()
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", linewidths=0.5)
plt.title("Correlation Heatmap - Walmart Sales Factors")
plt.tight_layout()
plt.savefig("correlation_heatmap.png", dpi=150)
plt.show()

print("\n✅ ALL GRAPHS COMPLETED & SAVED!")