def grade(m):
 return 'A' if m>=90 else 'B' if m>=75 else 'C' if m>=60 else 'D' if m>=40 else 'F'

def transform_data(df):
 df['Grade']=df['Marks'].apply(grade)
 df['Result']=df['Marks'].apply(lambda x:'Pass' if x>=40 else 'Fail')
 df['PerformanceScore']=df['Marks']*0.6+df['Attendance']*0.2+df['StudyHours']*2
 return df
