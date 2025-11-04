from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

API_KEY = "eb8c5b07407235c7f6268ea6171d5b27"

@app.route('/weather', methods=['GET'])
def get_weather():
    city = request.args.get('city')
    if not city:
        return jsonify({"error": "City not provided"}), 400

    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    print("🌍 API URL:", url)  # 👈 Add this line

    response = requests.get(url)
    print("Status Code:", response.status_code)  # 👈 Add this too

    if response.status_code != 200:
        print("Response:", response.text)  # 👈 See the exact error
        return jsonify({"error": "City not found"}), 404


    data = response.json()
    weather_data = {
        "city": data['name'],
        "temperature": data['main']['temp'],
        "description": data['weather'][0]['description'],
        "humidity": data['main']['humidity'],
        "icon": data['weather'][0]['icon']
    }
    return jsonify(weather_data)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)