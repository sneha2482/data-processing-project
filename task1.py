import pandas as pd

data = {
    'order_id': [1,2,3,4,5,6,7,8],
    'city': ['Vijayawada','Hyderabad','Vijayawada','Guntur','Hyderabad','Vijayawada','Guntur','Hyderabad'],
    'product': ['Mobile','Shirt','Mobile','Laptop','Mobile','Shirt','Mobile','Laptop'],
    'sales': [15000, 1200, 18000, 55000, 16000, 900, 20000, 60000]
}
df = pd.DataFrame(data)
print("Total Sales:", df['sales'].sum())
print(df.groupby('city')['sales'].sum())
print(df[df['sales']>15000])
