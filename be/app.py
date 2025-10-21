from flask import Flask, render_template, request, jsonify
import os

from tools.model import predict

# Create Flask app instance
app = Flask(__name__)

# Routes
@app.route('/')
def home():
    return predict()

@app.after_request
def handle_options(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, PUT, DELETE, OPTIONS"

    return response

# Run the app
if __name__ == '__main__':
    # Get port from environment variable or default to 5000
    port = 6969
    app.run(host='0.0.0.0', port=port)
