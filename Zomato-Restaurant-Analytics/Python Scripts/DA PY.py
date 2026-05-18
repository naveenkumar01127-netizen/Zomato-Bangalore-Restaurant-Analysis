import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

#Removed some column in excel 


df = pd.read_csv("C:/Users/navee/Downloads/short.csv", low_memory=False) 

#print(df.to_string())
#print(df.info())
#print(df.describe())
#print(df.isnull().sum())


df = df[~df.astype(str).apply(lambda row: row.str.contains("RATED", case=False).any(), axis=1)]
#print(df.to_string())

df = df.loc[:, ~df.columns.str.contains("^Unnamed")]

df['listed_in(type)'] = df['listed_in(type)'].replace("", pd.NA)
df['listed_in(type)'] = df['listed_in(type)'].ffill()
#print(df.to_string())

df['rate'] = df['rate'].replace("", pd.NA)
df['rate'] = df['rate'].fillna('NEW')
#print(df.to_string())

df['listed_in(city)'] = df['listed_in(city)'].replace("", pd.NA)
df['listed_in(city)'] = df['listed_in(city)'].ffill()
#print(df.to_string())

df.to_csv("C:/Users/navee/Downloads/tg.csv",index = False)

#After this i did some data cleaing in excel

df['cuisines'] = df['cuisines'].replace("", pd.NA).ffill()
#print(df.to_string())

df_unique = df.drop_duplicates(subset=["name", "listed_in(city)"])
#print(df.to_string())

df.to_csv("C:/Users/navee/Downloads/ts.csv",index = False)


































