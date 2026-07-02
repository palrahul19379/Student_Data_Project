import os

def clean_data(df):
 df=df.drop_duplicates()
 os.makedirs('output',exist_ok=True)
 df.to_csv('output/cleaned_data.csv',index=False)
 return df
