import pandas as pd

class DVRData:

    def __init__(self,df_sensor,list_parasite):
        self.df_sensor=df_sensor
        self.list_parasite=list_parasite

    def preprocess_DVR(self):

        self.df_sensor = DVRData.preparing_DVR_DF(self.df_sensor)
        df_press_sensor = DVRData.pivot_dataframe(self.df_sensor, 'state', 'Code', 'PressValue_numeric')
        df_flow_sensor = DVRData.pivot_dataframe(self.df_sensor, 'state', 'Code', 'FlowValue_numeric')

        # adding suffix to all column names of sensorsDVR
        df_press_sensor = df_press_sensor.add_suffix('_P')
        df_flow_sensor = df_flow_sensor.add_suffix('_F')
        #list_equipments = list(df_press_data.columns)+list(df_flow_data.columns)     # flow and pressure

        # Determining the correct sensors
        press_sensor = DVRData.determine_sensors_press(df_press_sensor)
        flow_sensor = DVRData.determine_sensors_flow(df_flow_sensor)


        DVR_df = pd.concat([df_press_sensor, df_flow_sensor], axis=1)
        df=DVR_df.copy()

        available_sensors =DVRData.merge_sensor(press_sensor, flow_sensor)
        DVR_df = DVR_df[available_sensors]

        df_for_soft_press=DVRData.remove_parasite(DVR_df,self.list_parasite)
        sensor_soft_press = DVRData.sensor_for_soft_press(df_for_soft_press)
        DVR_df_soft_press = df_for_soft_press[sensor_soft_press]

        DVR_df_soft_flow=DVRData.df_for_soft_flow(DVR_df)

        # DVR_df.rename(index={1:'value'}, inplace=True)

        return DVR_df_soft_flow,DVR_df_soft_press,df


    #merge lists of sensors flow and pressure
    @staticmethod
    def merge_sensor(list1,list2):
        # list1_copy=list1.copy()
        mergeList=list1+list2
        return mergeList


    # Dataframe for sensors that sent from DVR
    @staticmethod
    def preparing_DVR_DF(df):
    # حذف فاصله ها زا چپ و راست استرینگها
        df["Code"] = df["Code"].str.upper()
        df["Code"] = df["Code"].str.lstrip()
        df["Code"] = df["Code"].str.rstrip()
    # حذف فاصله ها زا چپ و راست استرینگها
        df["Type"] = df["Type"].str.upper()
        df["Type"] = df["Type"].str.lstrip()
        df["Type"] = df["Type"].str.rstrip()
    ## چون در یک زمان داده فرستاده نشده و زمان متفاوت است یک state درنظر می پیریم که همه یک وجه اشتراک داشته باشند
        df["state"] = 1
    # نوع داده هایی که می خواهیم را انتخاب می کنیم. شاید بتواند حذف شود چون دوباره در اخر کد دیتابیسها پاکسازی می شوند
        df = DVRData.select_type(df)
        # df=DVRData.MeregeCGS(df)
        df["PressValue_numeric"] = pd.to_numeric(df["PressValue"])
        df["FlowValue_numeric"] = pd.to_numeric(df["FlowValue"])
        df['PressValue_numeric'] = df['PressValue_numeric'].replace(-100, 0)
        df['FlowValue_numeric'] = df['FlowValue_numeric'].replace(-100, 0)

        df["FlowValue_numeric"] = df["FlowValue_numeric"]/1418.551446
        return df


    #for sensor dataframe
    @staticmethod
    def pivot_dataframe(dataframe,index,columns,values):
        df = dataframe.pivot_table(index=index, columns=columns, values=[values])
        df.columns = df.columns.map('{0[1]}'.format)
        return df

    #Determine correct sensors
    @staticmethod
    def determine_sensors_press(df):
        Nonezero_elements = df.columns[(df != 0).any(axis=0)]
        Nonezero_elements = list(Nonezero_elements)
        return Nonezero_elements

    @staticmethod
    def determine_sensors_flow(df):
        # Remove TBS from flow list
        # Nonezero_elements=[item for item in df.columns if 'TBS' not in item]
        list_removeType=['TBS']
        Nonezero_elements = [item for item in df.columns if not any(type in item for type in list_removeType)]
        return Nonezero_elements

    @staticmethod
    def remove_parasite(df,list_parasite):

        # parasite=[item+"_P" for item in list_parasite]
        aa=[col for col in list_parasite if col in df.columns]
        df2=df.drop(columns=[col for col in list_parasite if col in df.columns],errors='ignore')
        list_parasite=[col for col in df.columns if col not in df2.columns]
        return df2

    @staticmethod
    def select_type(df):
        df=df[df["Type"].isin(["CGS","TBS","MS"])]
        return df

    @staticmethod
    def MeregeCGS(df):
        if df['Code'].isin(['CGS 5735']).any():
            flow_8565 = df.loc[df['Code'].isin(['CGS 8565']), 'FlowValue'].values[0]
            flow_5735 = df.loc[df['Code'].isin(['CGS 5735']), 'FlowValue'].values[0]
            df.loc[df['Code'] == 'CGS 5735','FlowValue']=flow_8565+flow_5735
            df.loc[df['Code'].isin(['CGS 8565']), "FlowValue"] = 0

        if df['Code'].isin(['CGS 5771']).any():
            flow_8565 = df.loc[df['Code'].isin(['CGS 5771']), 'FlowValue'].values[0]
            flow_5735 = df.loc[df['Code'].isin(['CGS 5772']), 'FlowValue'].values[0]
            df.loc[df['Code'] == 'CGS 5771','FlowValue']=flow_8565+flow_5735
            df.loc[df['Code'].isin(['CGS 5772']), "FlowValue"] = 0
            # df.drop(df[df['Code']=='CGS 5772'].index,axis=0 , inplace=True) # if i want to delete this row
        return df


    @staticmethod
    def sensor_for_soft_press(df):
# We remove MS for softPressure
        list_ms=df.columns.str.contains('MS')
        # df_no_ms=df.loc[:,~list_ms]
    #   اگر بخواهیم ms ها هم در داده های train وارد شود
        df_no_ms = df
        #  المانهایی که مقادیر مساوی صفر هستند برای سافت فشار حذف می شوند
        Nonezero_elements = df_no_ms.columns[(df_no_ms != 0).any(axis=0)]
        Nonezero_elements = list(Nonezero_elements)
        return Nonezero_elements


# We just use CGS for softflow
    @staticmethod
    def df_for_soft_flow(df):
        list_CGS=df.columns.str.contains('CGS')
        df_soft_flow=df.loc[:,list_CGS]
        return df_soft_flow