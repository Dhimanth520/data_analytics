# import pandas as pd

# # Creating a DataFrame from a dictionary
# data = {'Name': ['Alice', 'Bob', 'Charlie'],
#         'Score': [85, 92, 78]}
# df = pd.DataFrame(data)
# print(df)

# import pandas as pd
# data=[1,2,3,4,5]
# s = pd.Series(data)
# print(s)

# import pandas as pd
# data = [10, 20, 30, 40]
# s = pd.Series(data)
# print(s)


# import pandas as pd
# data={'Name': ['Alice', 'Bob', 'Charlie'],
#         'Score': [85, 92, 78]}
# df=pd.DataFrame(data)
# df["Country"] = ["USA", "UK", "France"]

# print(df)
# print(df.head())
# print(df.tail(2))
# print(df.describe())
# print(df.info())
# print(df.shape)
# print(df.columns)
# print(df.dtypes)

# data = [[10, 20], [30, 40]]
# df = pd.DataFrame(data, columns=['A', 'B'])
# print(df)
# import pandas as pd

# data = {
#     "Name": ["Alice", "Bob", "Charlie"],
#     "Score": [85, 92, 78],
#     "Country": ["USA", "UK", "France"]
# }

# df = pd.DataFrame(data)

# print(df.head())        # First 5 rows
# # print(df.tail())        # Last 5 rows
# # print(df.shape)         # Shape
# # print(df.info())        # Info about DataFrame
# print(df.describe())    # Stats summary
# print(df.columns)       # Column names


import pandas as pd
import numpy as np
# s = pd.Series([1,2,3,np.nan,5,6,7])
# print(s)
# d=pd.date_range("20250909",periods=6)
# dF=pd.DataFrame(np.random.randn(6,4),index=d,columns=list("ABCD"))
# df=pd.DataFrame({"A":1,
#                  "B":pd.date_range("20250909",periods=4),
#                  "C":pd.Series(1,index=list(range(4)),dtype="float32"),
#                  "D":np.array([5]*4,dtype="int32"),
#                  "E":pd.Categorical(["test","train","test","train"]),
#                     "F":"foo"})
df=pd.Series(np.random.randn(3),name="My_series")
print(df)
# print(df.index)
# print(df.values)
# print(df.dtype)
# print(df.shape)
# print(df.sum())
# print(df.mean())
# print(df.ndim)
# print(df.size)
# print(df.head(2))
# print(df.tail(2))
# print(df.describe())
print(df.iloc[2])