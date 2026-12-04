import pandas as pd
data={
    'name': ['rishitha','ammulu','pari','sun','Happi','ammu','pranith'],
    'idno':['12','11','20','10','4','18','16'],
    'stdmark':['25','88','0','12','0','9','19'],
    }
df=pd.DataFrame(data)

df.to_csv('data1.csv',index=False)
df=pd.read_csv('data1.csv')
print(df)
df['stdmark'].replace(0,98,inplace=True)

print(df)
