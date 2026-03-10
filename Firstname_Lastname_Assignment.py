import pandas as pd

#Task--->

df = pd.read_csv("C:/Users/Phani/Downloads/orders.csv", index_col='order_id')

print(df.head())

print(df.tail())

#Task---->2

df.info()

#Speciafiacally for counting nulls per coulmn
print(df.isnull().sum())
df['order_date'] = pd.to_datetime(df['order_date'])


#Task--->
print(df.describe())

median_price = df['unit_price'].median()

print(f"Median_price: {median_price}")

print(df['unit_price'].skew())

mean_price = df['unit_price'].mean()
print(f"Mean_price: {mean_price} ")
# or
print("Mean:",df['unit_price'].mean())

if mean_price > median_price:
    print("Right_skewed(Positive)")
else:
    print("left_skewed(Negative)")





