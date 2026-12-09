from flask import Flask, jsonify
from flask_cors import CORS
import random

app = Flask(__name__)

CORS(app)

def analyze_water(ph, turbidity, tds, temperature):

    problems = []

    if not 6.5 <= ph <= 8.5:
        problems.append("Abnormal pH level")

    if turbidity > 5:
        problems.append("High turbidity")

    if tds > 500:
        problems.append("High TDS")

    if not 10 <= temperature <= 35:
        problems.append("Unusual temperature")

    if problems:
        return {
            "status": "Potentially Abnormal",
            "message": ", ".join(problems)
        }

    return {
        "status": "Normal Readings",
        "message": "All monitored parameters are within configured ranges."
    }


@app.route("/api/water")
def water_data():

    # Sample readings for demonstration
    ph = round(random.uniform(6.0, 9.0), 2)
    turbidity = round(random.uniform(1, 8), 2)
    tds = random.randint(100, 700)
    temperature = random.randint(20, 40)

    result = analyze_water(
        ph, turbidity, tds, temperature
    )

    return jsonify({
        "ph": ph,
        "turbidity": turbidity,
        "tds": tds,
        "temperature": temperature,
        "status": result["status"],
        "message": result["message"]
    })


@app.route("/")
def home():
    return "Water Quality Monitoring API is Running!"


if __name__ == "__main__":
    app.run(debug=True)