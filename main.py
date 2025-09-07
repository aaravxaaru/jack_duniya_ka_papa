# main.py
from flask import Flask, render_template, request, jsonify
import requests
import datetime
import wikipedia
import random

app = Flask(__name__)

@app.route("/")
def home():
    return "🚀 Rhys Flask AI Assistant is Running on Render!"

# --- Example: Get Time ---
@app.route("/time")
def get_time():
    now = datetime.datetime.now().strftime("%I:%M %p")
    return jsonify({"time": now})

# --- Example: Wikipedia ---
@app.route("/wiki")
def get_wiki():
    query = request.args.get("q", "")
    if not query:
        return jsonify({"error": "please provide ?q=your_topic"})
    try:
        result = wikipedia.summary(query, sentences=2)
        return jsonify({"query": query, "summary": result})
    except Exception as e:
        return jsonify({"error": str(e)})

# --- Example: Weather ---
@app.route("/weather")
def get_weather():
    city = request.args.get("city", "Delhi")
    API_KEY = "3dd7c190ed01f8da55319464c3eebdca"
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    try:
        data = requests.get(url).json()
        if data.get("cod") != 200:
            return jsonify({"error": data.get("message", "Invalid City")})
        return jsonify({
            "city": city,
            "temp": data["main"]["temp"],
            "desc": data["weather"][0]["description"],
            "humidity": data["main"]["humidity"]
        })
    except Exception as e:
        return jsonify({"error": str(e)})

# --- Example: Joke ---
@app.route("/joke")
def joke():
    jokes = [
        "Why don’t skeletons fight each other? Because they don’t have the guts!",
        "I told my computer I needed a break, and it said 'No problem, I’ll go to sleep.'",
        "Parallel lines have so much in common… it’s a shame they’ll never meet."
    ]
    return jsonify({"joke": random.choice(jokes)})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
