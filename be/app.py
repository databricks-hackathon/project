from flask import Flask, render_template, request, jsonify
import os
import threading
from tools.ai import ask, predict
from tools.fetch import scrape_news_titles
import time
import random
import json

# Create Flask app instance
app = Flask(__name__)

# Routes
@app.route('/')
def home():
    return "oopsie woopsie"

@app.route('/problems')
def get_problems():
    # list dir 'project/be/problems'
    problems = os.listdir('./problems')

    time.sleep(random.randint(1, 5))

    # randomly choose a json and return it
    return jsonify(json.load(open(f'./problems/{random.choice(problems)}')))

@app.route('/status')
def get_stations():
    # Get news article from query parameter or request body
    news_article = request.args.get('news_article')
    
    # If not found in query params, try to get from JSON body
    if not news_article and request.is_json:
        news_article = request.json.get('news_article')

    print("NEWS ARTICLE: ", news_article)
    
    # Default news article if none provided
    if not news_article:
        news_article = "BERRI-UQAM STATION IS CLOSED FOR MAINTENANCE."
    
    fetch_stations = ask(f"""
        NEWS ARTICLE: {news_article}
    
        give me the stations that are affected by this in quebec, montreal. add notes for each of the stations. format should be like this:

        [
            {{
                "name": "Station 1",
                "severity": "", # can be low, medium, high - this is ranked based on how much the problem is affecting the station.
                "notes": "Notes about the station such as how close it is to the station, what thep problems are, etc"
            }}
        ]
    """)
    
    return jsonify(predict(f'''
        NEWS ARTICLE: {news_article}

        Below is the list of stations that are affected by the news article:
    ''' + fetch_stations + '''
        
        provide the pridictions of the number of bikes available at each station and add anything useful to the notes (on TOP of what is already in the notes).

        return in json format.
        [
            "stations": [
                {
                    "name": "Station 1",
                    "severity": "", # can be low, medium, high
                    "lat": 40.7128,
                    "lon": -74.0060,
                    "num_bikes_available": 10,
                    "num_bikes_capacity": 20,
                    "notes": "Notes about the station"
                }
            ]
        ]
    '''))

@app.after_request
def handle_options(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, PUT, DELETE, OPTIONS"

    return response

def run():
    while True:
        print("Scraping news titles")
        time.sleep(10)

# Run the app
if __name__ == '__main__':

    # run 'run' in a thread
    # thread = threading.Thread(target=run)
    # thread.start()

    # Get port from environment variable or default to 5000
    port = 6969
    app.run(host='0.0.0.0', port=port)
