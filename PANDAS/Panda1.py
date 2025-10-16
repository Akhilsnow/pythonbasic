# PANDA SERIES

# import pandas as pd
# s=pd.Series([10,20,30,40])
# print(s)

# output
# 0    10
# 1    20
# 2    30
# 3    40

'''import pandas as pd
a=[10,20,30,40]
ser=pd.Series(a,index=['w','x','y','z'])
print(ser)'''

# output
# w    10
# x    20
# y    30
# z    40

# DATAFRAMES

'''import pandas as pd
data={
    'name':['akhil','asha','raj'],
    'age':[23,24,25],
    'city':['kochi','mumbai','pune']
}
df=pd.DataFrame(data)
print(df)'''

# output
#     name  age    city
# 0  akhil   23   kochi
# 1   asha   24  mumbai
# 2    raj   25    pune

# READING DATA FROM CSV
'''import pandas as pd
df=pd.read_csv('sample_people.csv')
print(df)'''

# READING DATA FROM JSON
'''import pandas as pd
df1=pd.read_json('employees.json')
print(df1)
print(df1.to_string())'''



