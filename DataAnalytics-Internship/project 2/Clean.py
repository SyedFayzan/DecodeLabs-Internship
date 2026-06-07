import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_excel("DemoDataset.xlsx")

print(df.isnull().sum())
print(df.info())
print(df.columns)
print(df.shape)
print(df.describe())
print(df["PaymentMethod"].unique())
print(df["PaymentMethod"].value_counts())
print(df.dtypes)
df["CouponCode"] = df["CouponCode"].fillna("No Coupon")
print(df.isnull().sum())
print(df.duplicated().sum())
print(df["Date"].dtype)
print("Dataset cleaned successfully!")
print(df.head())
print(df["Quantity"].mean())
print(df["TotalPrice"].mean())
print(df["UnitPrice"].mean())

print(df["Quantity"].median())
print(df["TotalPrice"].median())
print(df["UnitPrice"].median())
print(df["Quantity"].count())
print(df["Product"].value_counts())
df["Product"].value_counts().plot(kind="bar")

plt.title("Product Distribution")
plt.xlabel("Products")
plt.ylabel("Count")

plt.show()
df["PaymentMethod"].value_counts().plot(kind="pie", autopct="%1.1f%%")

plt.title("Payment Method Distribution")
plt.ylabel("")

plt.show()
print(df["OrderStatus"].value_counts())
df["OrderStatus"].value_counts().plot(kind="bar")

plt.title("Order Status Analysis")
plt.xlabel("Status")
plt.ylabel("Count")

plt.show()
plt.hist(df["TotalPrice"], bins=20)

plt.title("Total Price Distribution")
plt.xlabel("Price")
plt.ylabel("Frequency")

plt.show()
sns.boxplot(x=df["TotalPrice"])

plt.title("Outlier Detection")
plt.show()
plt.savefig("product_distribution.png")





