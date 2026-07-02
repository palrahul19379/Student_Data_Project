import pandas as pd

def load_data(path):
 df=pd.read_csv(path)
 print(df.head())
 print(df.tail())
 print(df.shape)
 print(df.columns)
 print(df.dtypes)
 return df
