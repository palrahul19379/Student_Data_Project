import pandas as pd

def generate_report(df,out):
 r=pd.DataFrame({'Total Students':[len(df)],'Passed':[df['Result'].eq('Pass').sum()],'Failed':[df['Result'].eq('Fail').sum()],'Highest Marks':[df['Marks'].max()],'Lowest Marks':[df['Marks'].min()],'Average Marks':[df['Marks'].mean()]})
 r.to_csv(out+'/report.csv',index=False)
 df.to_csv(out+'/final_dataset.csv',index=False)
