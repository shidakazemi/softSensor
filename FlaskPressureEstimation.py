from flask import Flask, request, jsonify, json
import pandas as pd
import MainSoft


app = Flask(__name__)


@app.route('/test', methods=['GET','POST'])
def mytest1():
     return "test "
######################################



@app.route('/GasPressureEstimation', methods=[ 'POST'])

def prediction():
    try:
        a = request.get_data(as_text=True)
        recieved_json = json.loads(a)
        telemetry_dic = recieved_json["Telemetry"]
        df_sensor = pd.DataFrame(telemetry_dic)
        df_sensor.to_csv("df_sensor.csv")

        obj_mainSoft= MainSoft.Soft(df_sensor)
        final_output = obj_mainSoft.Main()

        res=final_output.to_json(orient="records")
        return res

    except Exception as e:
        print(e)



if __name__ == '__main__':
    # app.run(host='0.0.0.0')
    app.run()