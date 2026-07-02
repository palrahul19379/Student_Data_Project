def analyze_data(df):
 print(df.describe())
 df[df['Marks']>=90].to_csv('output/toppers.csv',index=False)
 df[df['Result']=='Fail'].to_csv('output/failed_students.csv',index=False)
