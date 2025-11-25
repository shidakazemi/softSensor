import numpy as np
import pandas as pd

def DeleteNegative():
    df=pd.read_csv('flowResult.csv')
    df_p=pd.read_csv('pressureResult.csv')

    delet_col=[]
    for col in df.columns[2:]:
        if (df.loc[df['type']=='CGS',col]<0).any():
            delet_col.append(col)

    df.drop(delet_col , axis=1, inplace=True)
    df.to_csv('flowResult_deleteNegative.csv', index=False)

    df_p.drop(delet_col , axis=1, inplace=True)
    df_p.to_csv('pressureResult_deleteNegative.csv', index=False)
    return True

if __name__=='__main__':
    print(DeleteNegative())