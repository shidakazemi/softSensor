import pandas as pd

def round():
    df=pd.read_csv('flowResult.csv')
    df_rounded = df.round(4)
    df_rounded.to_csv('flowResult_sp4.csv')
    return True
print(round())