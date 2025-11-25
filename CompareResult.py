import pandas as pd


class compareResult:

    def __init__(self,df_report,df_DVR,df_soft):
        self.df_report=df_report
        self.df_DVR=df_DVR
        self.df_soft=df_soft

    def recounstructure_DVR_df(self):
        select_col=[item for item in self.df_DVR if "CGS" in item and "_F" in item]
        df=self.df_DVR[select_col]
        df_t=df.transpose().reset_index()
        df_t.columns=["name","value"]
        df_t=df_t.replace("_F","",regex=True)
        return df_t

    def create_soft_df(self):
        df_soft=self.df_soft[["Code","Value"]]
        df_soft=df_soft.rename(columns={"Code":"name" , "Value":"value" })
        return df_soft

    def sum_cgs(self,df):

        val_sum=df[df["name"].isin(["CGS 5735","CGS 8565"])][df.columns[1]].sum()
        df.loc[df["name"]=="CGS 5735" ,df.columns[1]]=val_sum
        df=df[df["name"]!="CGS 8565"]

        val_sum=df[df["name"].isin(["CGS 5771","CGS 5772"])][df.columns[1]].sum()
        df.loc[df["name"]=="CGS 5771" ,df.columns[1]]=val_sum
        df=df[df["name"]!="CGS 5772"]
        return df



    def compare(self):
        df_DVR=self.recounstructure_DVR_df()
        df_DVR=self.sum_cgs(df_DVR)

        df_soft=self.create_soft_df()
        df_soft=pd.concat([df_DVR,df_soft])
        df_soft=self.sum_cgs(df_soft)

        self.df_report=self.df_report.rename(columns={"value":"value_pipeline"})
        df_merge=df_soft.merge(self.df_report, on="name", how="inner")
        df_merge["error"]=abs(df_merge["value"].astype(float)-df_merge["value_pipeline"].astype(float))
        return df_merge