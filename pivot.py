import pandas as pd

df = pd.read_excel('supermarket_sales.xlsx')
df = df[['Customer Type', 'Product Line', 'Total Price']]

pivot_table = pd.pivot_table(index='Customer Type', columns='Product Line', values='Total Price',  aggfunc='sum' , data=df).round(0)
print(pivot_table)

pivot_table.to_excel('pivot_table.xlsx')