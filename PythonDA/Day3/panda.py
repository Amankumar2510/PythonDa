import pandas as pd
Aman = pd.DataFrame([1,2,3],columns= ['column_name'])
print(Aman)




import pandas as pd
saitm={
    'Name':["Aman","vansh","Ayush",'Jivesh','Harshit',],
    'Age': [1,19,20,20,18],
    'salary':[500000000,40000000,30000000,2000000,1000000]
}
saitm=pd.DataFrame(saitm)
print(saitm)
print(saitm.head(3))
print(saitm.shape)
saitm.rename(columns={'salary': 'Paisa'}, inplace = True)
print(saitm)
saitm.info()
saitm.describe()
saitm.to_csv('new_data.csv')
saitm.to_csv('new_data.csv', index=_False)
pd.read_csv(r"C:\Users\kdev2\new_data.csv")



