import xml.etree.ElementTree as ET
import os
import pandas as pd
import time
class Xml2:

    def __init__(self,xml_file):
        self.xml_file=xml_file

    def read_xml(self):
        self.tree = ET.parse(self.xml_file )
        root = self.tree.getroot()
        configuration_list=root.findall('CONFIGURATION')
        self.elements_list=configuration_list[0].findall('ELEMENTS')
        return True


    def create_df_report(self):
        list_name = []
        list_flow = []
        check = self.read_xml()
        delivery_list = self.elements_list[0].findall('Delivery')

        Supply_list = self.elements_list[0].findall('Supply')

        for delivery in delivery_list:
            del_name = delivery.get('Name')
            if 'tbs' in del_name:
                name = delivery.findall('NAME')[0].text

                # flow = delivery.findall('CURRFLOW')[0].findall('VAL')[0].text
                press_tbs = delivery.findall('CURRPRES')[0].findall('VAL')[0].text

                list_name.append(name.upper())
                list_flow.append(press_tbs)
                # list_valueType.append("Pressure")


        for delivery in Supply_list:
            del_name = delivery.get('Name')
            if  'cgs'  in del_name:
                name = delivery.findall('NAME')[0].text

                press_cgs = delivery.findall('CURRFLOW')[0].findall('VAL')[0].text

                list_name.append(name.upper())
                list_flow.append(press_cgs)
                # list_valueType.append("Flow")
        df = pd.DataFrame({'name': list_name, 'value': list_flow },index=None)
        df.to_csv("Result\\pipeline_result.csv")


        # list_Code=[str(item).upper() for item in list(df['name'])]
        # list_type=[item.split( )[0] for item in list_Code]
        # list_value=list(df['flow'])
        #
        # df={"Code":list_Code,
        #     "Type":list_type,
        #     "Value":list_value,
        #     "Sensor":["Flow" for i in range(len(list_Code))]
        #     # "Time":[int(time.time()) for i in range(len(list_Code))]
        #     }
        # flow_send=pd.DataFrame(df)

        return df



