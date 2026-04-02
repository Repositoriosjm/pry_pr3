from flask import Flask, send_from_directory, jsonify, request
from flask_cors import CORS
import requests
import os

app = Flask(__name__)
CORS(app)

PORT = 8080


@app.route('/')
def index():
    return send_from_directory(os.getcwd(), 'index.html')


@app.route('/mapa.html')
def mapa():
    return send_from_directory(os.getcwd(), 'mapa.html')

@app.route('/datos_nasa')
def datos_nasa():
    lat = request.args.get('lat')
    lon = request.args.get('lon')
    
    url = f"https://power.larc.nasa.gov/api/temporal/climatology/point?parameters=T2M,PRECTOTCORR,ALLSKY_SFC_SW_DWN,RH2M,WS2M&community=RE&longitude={lon}&latitude={lat}&format=JSON"
    
    try:
        response = requests.get(url, timeout=10)
        return jsonify(response.json())
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=PORT, debug=True)

