import pandas as pd
from datetime import datetime

class CreateData:

    def __init__(self,df_soft,df_DVR,dic_ms):
        self.df_soft=df_soft
        self.df_DVR=df_DVR
        self.dic_ms=dic_ms
        self.df_pattern=pd.DataFrame()

    # def sort_df_DVR(self):
    #     type_equipment = ["CGS"]
    #     list_y = [item for item in list_equipments if
    #               any(type in item for type in type_equipment)]
    #


    def read_pattern(self):
        self.df_pattern=pd.read_csv("projectFiles\df_pattern.csv")
        return self.df_pattern

    # def merge_df(self):
    #     self.df_test_pipeline = pd.concat([self.df_test_pipeline, self.df_DVR.transpose()])
    #     return self.df_test_pipeline

    def check_time(self):
        time_now=datetime.now()
        hour_now=time_now.hour
        return hour_now

    def  select_flow_press(self):
         pass

######################### New Class ############################
class SelectPressureFlow(CreateData):

    def select_data(self):
        df_test_pipeline=self.pressure_CGS()

        # flow mrs and cap
        self.df_pattern = self.read_pattern()
        hour_now = self.check_time()
        self.df_pattern = self.df_pattern[["Code", str(hour_now)]]
        df_MRS_CAP = self.determine_CAP_MRS()
        df_test_pipeline=pd.concat([df_test_pipeline,df_MRS_CAP])
        df_MS = self.flow_MS()
        df_test_pipeline=pd.concat([df_test_pipeline,df_MS])
        df_TBS=self.flow_TBS()
        df_test_pipeline=pd.concat([df_test_pipeline,df_TBS])

        return df_test_pipeline

    def determine_CAP_MRS(self):
        df_MRS_CAP = self.df_pattern[self.df_pattern["Code"].str.contains('MRS|CAP')]
        df_MRS_CAP.set_index('Code', inplace=True)
        df_MRS_CAP.columns = ['value']
        return df_MRS_CAP

    def pressure_CGS(self):
        cgs_flow_in_DVR = [item for item in self.df_DVR.columns if "CGS" in item and "_P" in item]
        df_cgs_DVR=self.df_DVR[cgs_flow_in_DVR]
        df_cgs_DVR_t=df_cgs_DVR.transpose()
        df_cgs_DVR_t.columns=["value"]
        df_cgs_DVR_t.index = df_cgs_DVR_t.index.str.replace('_P', '', regex=False)
        return  df_cgs_DVR_t

    def flow_MS(self):
        ms_flow_in_DVR=[item for item in self.df_DVR.columns if "MS" in item and "_F" in item]
        ms_flow= [item for item in ms_flow_in_DVR if item in self.dic_ms["MS_DVR"]]

        df_ms_DVR=self.df_DVR[ms_flow]
        df_ms_DVR_t=df_ms_DVR.transpose()
        ms_flow=[item.replace("_F","") for item in ms_flow]

        df_ms_DVR_t.columns=["value"]
        df_ms_DVR_t.index = df_ms_DVR_t.index.str.replace('_F', '', regex=False)

        df2=self.df_pattern.set_index('Code')
        df2= df2[df2.index.str.contains('MS')]
        ms_not_in_DVR=[item for item in df2.index if item not in ms_flow]
        df=df2.loc[ms_not_in_DVR]
        df.columns=['value']

        df_ms_DVR_t=pd.concat([df_ms_DVR_t,df])
        return df_ms_DVR_t

    def flow_TBS(self):
        df_tbs=self.df_soft
        df_tbs.index = df_tbs.index.str.replace('_F', '', regex=False)
        return df_tbs

    def manual(self):
        self.df_pattern
        return True


    def flow_CGS(self):
        pass