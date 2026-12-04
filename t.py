import pandas as pd
df=pd.read_csv('data1.csv')
print(df)
#print(df.head())
#print(df.tail())
#print(df.describe())
#print(df.info())
#print(df.isnull().sum())
df['temp']=df['temp'].replace(0,df['temp'].mean())
df['hum']=df['hum'].replace(0,df['hum'].mean())
df['ws']=df['ws'].replace(0,df['ws'].mean())

print(df)
