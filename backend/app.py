from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import pandas as pd

app =Flask(__name__)
CORS(app)

model = joblib.load('fire_model.pkl')
@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()

    temp = data.get('temp')
    humidity = data.get('humidity')
    wind = data.get('wind_speed')

    input_df = pd.DataFrame([[temp, humidity, wind]],
                            columns = ['temp', 'humidity', 'wind_speed'])
    
    prediction = model.predict(input_df)[0]

    return jsonify({"risk_score": round(prediction, 2)})

if __name__ == '__main__':
    app.run(port=5000, debug=True)