import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv('sales.csv')
''' sales.csv
Sale ID,Store,Year,Month,Day,Time,Brand,Product,Trade Price,Customer Price,Discounted,Payment Method
25966,Carlisle,2023,1,1,09:40,Beats,Beats Studio Buds,99.99,149.99,False,card
25967,Leeds,2023,1,1,10:07,Beats,Beats Studio Buds,99.99,149.99,False,card
25968,Carlisle,2023,1,1,11:04,Sony,A90J TV,2299.99,2999.99,False,card
25969,Leeds,2023,1,1,11:17,Jabra,Elite 85t,149.99,229.99,False,card
25970,Carlisle,2023,1,1,11:53,Apple,Macbook Air,699.99,999.99,False,card
25971,Leeds,2023,1,1,12:00,Jabra,Elite 85t,149.99,229.99,False,card
25972,Leeds,2023,1,1,12:29,Dell,Alienware Gaming Desktop,1599.99,2399.99,False,card
25973,Newcastle,2023,1,1,12:43,Apple,Apple Watch 7,299.99,399.99,False,card
25974,Carlisle,2023,1,1,12:59,Apple,iPhone 12,599.99,799.99,False,card
25975,Carlisle,2023,1,1,13:16,Apple,MagSafe Charger,23.99,39.99,False,card
25976,Newcastle,2023,1,1,14:14,Microsoft,Surface Laptop 4,899.99,1299.99,False,cash
25977,Carlisle,2023,1,1,14:30,Jabra,Elite 85t,149.99,229.99,False,card
25978,Leeds,2023,1,1,14:59,Microsoft,Surface Laptop 4,899.99,1039.99,True,card
25979,Newcastle,2023,1,1,15:28,Oculus,Quest 2 VR Headset,249.99,299.99,False,card
25980,Newcastle,2023,1,1,15:42,Sony,PlayStation 5,399.99,499.99,False,card
25981,Carlisle,2023,1,1,16:08,Nvidia,GeForce RTX 3090 GPU,1499.99,1999.99,False,cash
25982,Newcastle,2023,1,1,16:08,Apple,AirTags,19.99,29.99,False,card
25983,Newcastle,2023,1,1,16:17,Sony,PlayStation 5,399.99,499.99,False,card
25984,Newcastle,2023,1,2,09:24,Apple,iPhone 12,599.99,799.99,False,card
'''
# ai
print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")

# ii
total_of_sales = df['Customer Price'].sum()
print(f"Total Sales: {total_of_sales}")

average_sale = df['Customer Price'].mean()
print(f"Average Sale Amount: {average_sale}")

print(f"Sale ID range: {df['Sale ID'].min()} to {df['Sale ID'].max()}")

discounted_sales_count = df[df['Discounted'] == True].shape[0]
print(f"Number of discounted sales: {discounted_sales_count}")

card_payments_count = df[df['Payment Method'] == 'card'].shape[0]
print(f"Percentage of card payments: {round((card_payments_count / df.shape[0]) * 100)}%")

# bi
most_expensive_sale_price = df.loc[df['Customer Price'].idxmax()]
print(f"Most expensive sale: {most_expensive_sale_price['Customer Price']} for {most_expensive_sale_price['Product']}")

# bii
highest_sale_count = df['Product'].value_counts().idxmax()
print(f"Product with the highest number of sales: {highest_sale_count}")

# biii
highest_brand_count = df['Brand'].value_counts().idxmax()
print(f"Brand with the highest number of sales: {highest_brand_count}")

# biv
top_products = df.groupby('Product')['Customer Price'].sum().nlargest(10)
top_products.plot(kind='bar')
plt.xticks(rotation=45)
plt.title('Top 10 Products by Total Sale Revenue')
plt.savefig("top_ten_by_total_revenue")
plt.show()

# ci
best_month = df.groupby('Month')['Customer Price'].sum().idxmax()
print(f"Month with the highest total sales: {best_month}")

# cii
monthly_sales = df.groupby(['Month', 'Store'])['Customer Price'].sum().unstack()
monthly_sales.plot(kind='line', marker='o')
plt.xlabel('Month')
plt.ylabel('Total Sales')
plt.title('Total Sales by Month for Each Store')
plt.savefig("total_sales_by_month_for_each_store")
plt.show()

# di
def hours_as_decimal(time_str):
    hours, minutes = map(int, time_str.split(':'))
    return hours + minutes / 60

# dii

df['Time (Decimal)'] = df['Time'].apply(hours_as_decimal)
df['Time (Decimal)'].hist(bins=32)
plt.xlabel('Time (Decimal)')
plt.ylabel('Frequency')
plt.title('Histogram of Sale Times (Decimal)')
plt.savefig("histogram_of_sale_times_decimal")
plt.show()

# ei
df['Profit'] = df['Customer Price'] - df['Trade Price']
df.groupby('Store')['Profit'].sum().plot(kind='bar')
plt.xlabel('Store')
plt.ylabel('Total Profit')
plt.title('Total Profit by Store')
plt.savefig("total_profit_by_store")
plt.show()

# eii
lost_sales = df[df['Time (Decimal)'] < 10]['Profit'].sum()
print(f"Lost sales: {lost_sales}")
