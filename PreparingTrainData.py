import pandas as pd


class PrepaingTrainData:

#We have 2 dataFrames in excel file for flow and pressure
    def preparing_train_data(self):
# DataDriven
        df_press_data=pd.read_csv("projectFiles\pressureData.csv")
        df_flow_data=pd.read_csv("projectFiles\\flowdata.csv")
        df_press_data=PrepaingTrainData.prepration_dataFrame(df_press_data)
        df_flow_data=PrepaingTrainData.prepration_dataFrame(df_flow_data)
# adding suffix to all column names of database
        df_press_data=df_press_data.add_suffix('_P')
        df_flow_data=df_flow_data.add_suffix('_F')
        list_equipments = list(df_press_data.columns)
#merging flow and pressure dataFrames as one
        df=PrepaingTrainData.merge_dataframe(df_press_data,df_flow_data)
        return df



    #for datadriven dataframe
    @staticmethod
    def prepration_dataFrame(df):
        df["type"] = df["type"].str.upper()
        df.insert(0, "name", df["type"] + " " + df["Code"].astype(str))
        # df.insert(0, "name", df["Code"].astype(str))
        df.drop(["Code", "type"], axis=1, inplace=True)
        df = df.transpose()
        new_header = df.iloc[0]
        df.columns = new_header
        df.drop("name", axis=0, inplace=True)
        return df



    #merge flow and pressure dataframe
    @staticmethod
    def merge_dataframe(df1,df2): # df2 flow
        list_col = list(df2.columns)
        list_cgs = [item for index, item in enumerate(list_col) if ("CGS" and "_F") in item]
        total_flow = df2[list_cgs].sum(axis=1)
        df2["TotalFlow"] = total_flow
        df2 = pd.concat([df1, df2], axis=1)
        # df = df1
        return df2
