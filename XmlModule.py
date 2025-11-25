import random
import xml.etree.ElementTree as ET
import os
import pandas as pd
class Xml:


    def __init__(self,data):
        # self.xml_file=xml_file
        self.data=data
        self.export_xml = os.path.abspath(os.path.join(os.path.dirname(__file__), "Result\GasEdited.xml"))
        self.base_xml = os.path.abspath(os.path.join(os.path.dirname(__file__), "projectFiles\Gasbase.xml"))
        self.manual_value=pd.DataFrame()

    def read_xml(self):
        self.tree = ET.parse(self.base_xml )
        root = self.tree.getroot()
        configuration_list=root.findall('CONFIGURATION')
        self.elements_list=configuration_list[0].findall('ELEMENTS')
        return True

    def create_xml(self):

        self.manual_value=pd.read_csv("projectFiles\manualValue.csv")
        with open("Result\logFile", 'w', encoding='utf-8') as file:
            file.write("برای نقاط زیر مقداری برای محاسبه flow ست نشده است. \n")
            file.write(" در فایل manualValue دستی وارد شود ")

        check=self.read_xml()
        supply_list=self.elements_list[0].findall('Supply')
        delivery_list = self.elements_list[0].findall('Delivery')
        for supply in supply_list:
            name=supply.get('Name')
            val=self.compare_data_with_xml(name)
            supply.findall('PMAX')[0].text=str(val)
            initial_mod = supply.findall('MODE_Initial')[0]
            initial_mod.text='Max Pressure'


        for delivery in delivery_list:
            name=delivery.get('Name')
            val = self.compare_data_with_xml(name)
            initial_mod = delivery.findall('MODE_Initial')[0]

            if 'TBS' in name:
                delivery.findall('FLMX')[0].text = str(val)
                # delivery.findall('CHECK')[0].text = 'Yes'
                # delivery.findall('LOCK')[0].text = 'No'
                initial_mod.text = 'Max Flow'
            else:
                delivery.findall('FLMX')[0].text = str(val)
                initial_mod.text = 'Max Flow'

        self.tree.write(self.export_xml, xml_declaration=True, encoding='utf-8')

        return True


    def compare_data_with_xml(self,element_name):
        if element_name in (self.data.index):
            element_val=round(list(self.data.loc[self.data.index==element_name,'value'])[0],5)
            # شرط اینکه  فشار cgs ای صفر باشد در اینجا بررسی شود
            if "CGS" in element_name.upper() and element_name==0:
                element_val = round(list(self.manual_value.loc[self.manual_value['Code'] == element_name, 'Value'])[0],
                                    5)

        elif element_name in (self.manual_value['Code']):
            element_val=round(list(self.manual_value.loc[self.manual_value['Code']==element_name,'Value'])[0],5)

        else:
             with open("Result\logFile", 'a') as file:
               file.write("\n " + element_name)
        return element_val

    def replace_flow_tbs(self,tbs_code):
        rand=random.uniform(0.08,0.11)
        return rand


if __name__=='__main__' :
    filepathd = os.path.abspath(os.path.join(os.path.dirname(__file__), "GasBase.xml"))
    obj=Xml(filepathd)
    obj.create_xml()