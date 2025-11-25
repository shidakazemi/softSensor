import xml.etree.ElementTree as ET
import os
# import pandas as pd


def create_base_xml():

    base_xml = os.path.abspath(os.path.join(os.path.dirname(__file__), "Gas.xml"))

    tree = ET.parse(base_xml)
    root = tree.getroot()
    configuration_list = root.findall('CONFIGURATION')
    elements_list = configuration_list[0].findall('ELEMENTS')

    supply_list = elements_list[0].findall('Supply')
    delivery_list = elements_list[0].findall('Delivery')
    for supply in supply_list:
        name = supply.get('Name')
        # val = self.compare_data_with_xml(name)
        supply.findall('PMAX')[0].text = ""
        supply.findall('PMIN')[0].text = ""

        # initial_mod = supply.findall('MODE_Initial')[0]
        # initial_mod.text = 'Max Pressure'

    for delivery in delivery_list:
        name = delivery.get('Name')
        # val = self.compare_data_with_xml(name)
        # initial_mod = delivery.findall('MODE_Initial')[0]
        delivery.findall('FLMX')[0].text = ""
        delivery.findall('PMAX')[0].text = ""
        delivery.findall('PMIN')[0].text = ""

    tree.write(base_xml, xml_declaration=True, encoding='utf-8')

    return True







if __name__=='__main__' :
    create_base_xml()