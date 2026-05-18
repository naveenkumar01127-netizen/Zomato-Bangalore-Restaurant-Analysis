import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


df = pd.read_csv("C:/Users/navee/Downloads/ts.csv", low_memory=False)

df['rate'] = df['rate'].replace('NEW', '0/0').fillna('0/0')

df['rate'] = df['rate'].apply(lambda x: x.split('/')[0])
df['rate'] = pd.to_numeric(df['rate'], errors='coerce')


df['APX.cost for two'] = df['APX.cost for two'].astype(str)
df['APX.cost for two'] = df['APX.cost for two'].str.replace(',', '')
df['APX.cost for two'] = pd.to_numeric(df['APX.cost for two'], errors='coerce')


df['online_order_num'] = df['online_order'].map({'Yes': 1, 'No': 0})

df['book_table_num'] = df['book_table'].map({'Yes': 1, 'No': 0})

#print(df.info())

df.groupby('online_order')['rate'].mean()
df.groupby('online_order')['rate'].mean().plot(kind='bar')
plt.title("Average Rating vs Online Order")
plt.ylabel("Average Rating")
plt.show()

df.groupby('book_table')['votes'].mean()
df.groupby('book_table')['votes'].mean().plot(kind='bar')
plt.title("Average Votes vs Table Booking")
plt.ylabel("Average Votes")
plt.show()


df[['APX.cost for two', 'rate']].corr()
plt.scatter(df['APX.cost for two'], df['rate'])
plt.xlabel("Cost for Two")
plt.ylabel("Rating")
plt.title("Cost vs Rating")
plt.show()

top_locations = df.groupby('location')['rate'].mean().sort_values(ascending=False).head(10)
top_locations
top_locations.plot(kind='barh')
plt.title("Top 10 Locations by Rating")
plt.xlabel("Average Rating")
plt.show()

df.groupby('rest_type')['rate'].mean().sort_values(ascending=False).head(10)
df.groupby('rest_type')['rate'].mean().sort_values(ascending=False).head(10).plot(kind='barh')
plt.title("Top Restaurant Types by Rating")
plt.ylabel("Average Rating")
plt.show()



df.to_csv("C:/Users/navee/Downloads/DA SHEET.csv",index=False)






















