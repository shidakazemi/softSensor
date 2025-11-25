import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.multioutput import MultiOutputRegressor
import pickle  # For saving the model
from sklearn.model_selection import train_test_split
import XmlModule


class GasSoftSensor:

    def __init__(self,df_DVR,df_train,list_parasite, type_soft):
        # self.df_sensor="Result\df_sensor.csv"
        self.df_DVR=df_DVR
        self.df_train=df_train
        self.list_parasite=list_parasite
        self.type_soft=type_soft
        self.list_equipments=[]


    def preprocessing(self):
#Generate datd for test
        self.sensor_soft=list(self.df_DVR.columns)
        self.list_equipments=list(self.df_train.columns)

        X, y = prepration_X_Y(self.df_train, self.list_equipments, self.sensor_soft,self.type_soft)
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.01, random_state=42)
        self.predictEquipment=list(y_train.columns)
        return X_train,y_train


    def creating_model(self,X_train,y_train):
        model = MultiOutputRegressor(LinearRegression())  # Regreassion
        # model = MLPRegressor(hidden_layer_sizes=(20,), max_iter=30000, solver='sgd', random_state=42)  #ANN
        model.fit(X_train, y_train)
# Save the trained model using pickle
        with open('linear_model.pkl', 'wb') as file:
            pickle.dump(model, file)
        return model


    def Prediction(self,data_dvr):
        with open('linear_model.pkl', 'rb') as file:
            model = pickle.load(file)
        predictions = model.predict(data_dvr)
        return predictions


    def group_model(self,X_train,y_train,list_X):
        X_column=[item for item in list_X if item in list(self.df_DVR.columns)]
        df_result=pd.DataFrame()
        if len(X_column)!=0:
            y_column=[item for item in list_X if item in list(y_train.columns)]
            self.creating_model(X_train[X_column], y_train[y_column])
            dvr_data = self.df_DVR[X_column]
            res=self.Prediction(dvr_data)
            list_predict = [i for i in res[0]]
            df_result = pd.DataFrame(list_predict, y_column, columns=["value"])
        return df_result

    def Main_group(self,dic_group:dict):

        X_train,y_train=self.preprocessing()
        df_result_1=pd.DataFrame()
        list_group=[item.split(',') for item in list(dic_group.values())]
        list_group= [['TBS 5717_P', 'TBS 5716_P', 'TBS 5715_P', 'TBS 5714_P', 'CGS 5688_P', 'CGS 5688_F'],
         ['TBS 5760_P', 'TBS 5757_P', 'TBS 7257_P', 'TBS 4711_P', 'TBS 4807_P', 'TBS 4061_P', 'TBS 5436_P',
          'TBS 9978_P', 'TBS 5916_P', 'TBS 5755_P', 'CGS 5738_P', 'CGS 5738_F'],['CGS 5736_P','TBS 5744_P'],
         ['TBS 3878_P', 'TBS 5786_P', 'TBS 1536_P', 'CGS 5773_P', 'CGS 5773_F'],['TBS 5754_P','TBS 5753_P','CGS 5737_P','CGS 5737_F'],
                     ['CGS 5735_F','CGS 5735_P','CGS 8565_P','CGS 8565_F','TBS 9609_P'],['TBS 4467_P','TBS 5701_P','TBS 5699_P','CGS 5688_P','TBS 5693_P','TBS 5714_P','CGS 5688_F'],
                     ['CGS 5737_F','CGS 5737_P','TBS 5756_P'],['TBS 5742_P','TBS 5231_P','TBS 5761_P','TBS 7361_P']]
# predicting each graoup
        for i in range(0, len(dic_group)):
            df_predict = self.group_model(X_train, y_train, list_group[i])
            df_result_1 = pd.concat([df_result_1, df_predict])

        y_combined = list(df_result_1.index)  # The values that have been calculated
        y_new = [item for item in y_train if item not in y_combined]

# predicting rest items
        self.creating_model(X_train, y_train[y_new])
        predict_y_new = self.Prediction(self.df_DVR)
        list_predict = [i for i in predict_y_new[0]]
        df_result_2 = pd.DataFrame(list_predict, y_new, columns=["value"])

#merging results for grouping and the rest
        result_df = pd.concat([df_result_1, df_result_2])
        result_df_t = result_df.transpose()

#for showing in Sahand we must remove parasite sensors
        result_df_t = df_without_parasite(result_df_t, self.list_parasite) # سطری

# sorting DataFrame to send to DVR
        df_for_send=convert_df_for_send_DVR(result_df_t,self.type_soft)
# result_df has parasite sensors but df_for_send not
        return result_df,df_for_send


    def Main(self):
        X_train,y_train=self.preprocessing()

# predicting rest items
        self.creating_model(X_train, y_train)
        predict_y_new = self.Prediction(self.df_DVR)
        list_predict = [i for i in predict_y_new[0]]
        result_df= pd.DataFrame(list_predict, list(y_train.columns), columns=["value"])

# convert negative into zero
#         result_df_t[result_df_t<0]=0
        result_df_t=convert_zero(result_df).transpose()
        # result_df_t = result_df.transpose()

#for showing in Sahand we must remove parasite sensors
        result_df_t = df_without_parasite(result_df_t, self.list_parasite) # سطری

# sorting DataFrame to send to DVR
        df_for_send=convert_df_for_send_DVR(result_df_t,self.type_soft)
        return result_df,df_for_send



# select tbs s as targets
def create_Y(df,list_equipments,type_soft):
    type_equipment=type_y(list_equipments,type_soft)
    list_y = [item for item in type_equipment if item not in list(df.columns)]
    return list_y


# Changing the dataframe based on the existing sensors
def prepration_X_Y(df,list_equipments,available_sensors,type_soft):
    X = df[available_sensors]
    y_columns = create_Y(X,list_equipments,type_soft)
    Y=df[y_columns]
    return (X, Y)

#for tbs or .. aren in
def df_without_parasite(df,list_parasite):
    delete_col=[item for item in df.columns if item in list_parasite]
    df=df.drop(columns=delete_col)
    return df

def type_y(list_equipments,type_soft):
    type_equipment=["TBS"]
    list_y = [item for item in list_equipments if
              any(type in item for type in type_equipment)]
    if type_soft=="Press":
        list_y=[item  for item in list_y if "_P" in item]
    elif type_soft=="Flow":
        list_y=[item  for item in list_y if "_F" in item]

    return list_y



def convert_zero(df):
    df.to_csv("Result\\real_flow.csv")
    df2=df.loc[df["value"]<0.07 ]
    negative_flow=df2.index
    # df2=df2.apply(XmlModule.Xml(1).replace_flow_tbs,axis=0)
    for item in df2.index:
        df.loc[item,"value"]=XmlModule.Xml(1).replace_flow_tbs(item)
    return df




def convert_df_for_send_DVR(df,type_soft):

    list_Code = [item.split("_")[0] for item in list(df.columns)]
    list_type = [item.split()[0] for item in list_Code]
    list_value = list(df.iloc[0])

    df = {"Code": list_Code,
          "Type": list_type,
          "Value": list_value,
          "Sensor": [type_soft for i in range(len(list_Code))]
          # "Time":[int(time.time()) for i in range(len(list_Code))]
          }
    df_for_DVR = pd.DataFrame(df)
    return df_for_DVR


if __name__ == '__main__':
    obj=GasSoftSensor().Main()
    # soft.Main()

