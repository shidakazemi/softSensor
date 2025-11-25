import datetime

import SoftSensor
import CleanDVRData
import pandas as pd
import CreateDataForPipline
import XmlModule
import Pipeline
import os
import ReadReport
import time
import PreparingTrainData
import Setting
import CompareResult

class Soft:

    def __init__(self,df_sensor):
        self.df_sensor=df_sensor

    datetimee=""

    def Main(self):

        try:
            datee=str(datetime.datetime.now().date())
            timee=datetime.datetime.now().strftime("%H-%M-%S")
            datetimee=datee+"T"+timee

            # if tag_grouping=1 we use grouping for calculating soft especially for pressure
            tag_grouping=1
            obj_setting=Setting.Setting()

            # res_group is a cictionary of groups if there are groups else is none
            res_group=obj_setting.group()
            if res_group==None :
                tag_grouping=0

            # List of sensors that cause interference in the network
            list_parasite=obj_setting.parasite()

            # the output is a dictionary of MS s that specifies where to get the data from (DVR or pattern).
            dic_ms=obj_setting.status_MS()


            # reconstruction data taken from DVR - the outputs are 2 dataframes for pressure soft and flow soft
            obj_DVRData=CleanDVRData.DVRData(self.df_sensor,list_parasite)
            df_DVR_soft_flow,df_DVR_soft_press,DVR_df=obj_DVRData.preprocess_DVR()

            # reconstruction data for train
            df_train=PreparingTrainData.PrepaingTrainData().preparing_train_data()

            # calculating pressure soft
            obj = SoftSensor.GasSoftSensor(df_DVR_soft_press,df_train, list_parasite,"Press")
            if tag_grouping==1:
                press_soft, press_send_DVR = obj.Main_group(res_group)
            else :
                press_soft, press_send_DVR = obj.Main()

            ########### ورود داده دستی ##########
            #
            ## create_press_soft=pd.read_csv("create_pressure_soft.csv",index_col=0)
            ## press=press_send_DVR.merge(create_press_soft,on='Code',how='right')
            ## press=press.drop(columns='Value')
            ## press_send_DVR=press.rename(columns={'value':'Value'})

            ######################################
            create_data=pd.read_csv("create_pressure.csv")
            if not create_data.empty:
                df_result=press_send_DVR.copy()
                df_result=df_result.drop(columns=['Value'])
                df_result=df_result.merge(create_data[['Code','Value']], on='Code',how='left',suffixes=('','_create_pressure'))
                df_result['Value']=df_result['Value'].combine_first(press_send_DVR['Value'])
                press_send_DVR=df_result.copy()
            #####################################

            press_soft.to_csv("Result\\result_soft_pressure.csv")

            # calculating pressure soft - we dont need grouping then we use Main function
            list_parasite=[]
            obj = SoftSensor.GasSoftSensor(df_DVR_soft_flow,df_train, list_parasite,"Flow")
            flow_soft,flow_send_DVR = obj.Main()

            flow_soft["value"]= flow_soft["value"]*1418.551
            flow_soft.to_csv("Result\\result_soft_flow.csv")

            # preparing Excel for Pipeline
            obj_SelectPressureFlow=CreateDataForPipline.SelectPressureFlow(flow_soft,DVR_df,dic_ms)
            df_for_pipeline=obj_SelectPressureFlow.select_data()
            df_for_pipeline.to_csv("Result\\dataForPipeline.csv")

            # creating XML for Pipeline
            obj_XmlModule=XmlModule.Xml(df_for_pipeline)
            check=obj_XmlModule.create_xml()

            network_xml= os.path.abspath(os.path.join(os.path.dirname(__file__), "Result\GasEdited.xml"))
            result = Pipeline.RunPipeline.run_pipeline_com(network_xml)

            report_xml= os.path.abspath(os.path.join(os.path.dirname(__file__), "PipelineResult\demo.reports.xml"))
            obj_read_report=ReadReport.Xml2(report_xml)
            df_report=obj_read_report.create_df_report()

            obj_compareResult=CompareResult.compareResult(df_report,DVR_df,press_send_DVR)
            df_compare=obj_compareResult.compare()

            df_compare.to_csv("Result\df_compare.csv")
            name=f"df_compare_{datetimee}"+".csv"
            df_compare.to_csv("Result\pipeline"+f"\{name}")

            err=df_compare["error"].mean()
            # if for show flow
            if err<=10:
                pass
            #
            flow_send_DVR["Value"]= flow_send_DVR["Value"]*1418.551
            df_merge_flow_press=pd.concat([press_send_DVR,flow_send_DVR])

            return df_merge_flow_press
        except Exception as e:
            print(e)

if __name__ == '__main__':
    df_sensor = pd.read_csv("Result\df_sensor.csv")
    soft=Soft(df_sensor).Main()