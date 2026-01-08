"""
app.py

This module defines a simple Flask web application with CORS enabled,
intended for deployment on Google Cloud Run or similar environments.

It provides two endpoints:
1. "/"        → Returns a simple greeting to verify that the service is running.
2. "/submit"  → Accepts donation submission data via POST request and
                returns a JSON confirmation message.

Features:
- CORS enabled for all routes and origins to support cross-domain frontend clients.
- Handles both preflight (OPTIONS) and actual (POST) requests for browser compatibility.
- Configured to run on a dynamic port defined by the "PORT" environment variable (required by Cloud Run).
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import os

# ---------------------------------------------------------------------
# Application Setup
# ---------------------------------------------------------------------

# Initialize the Flask application
app = Flask(__name__)

# Enable Cross-Origin Resource Sharing (CORS)
# This allows frontend applications (e.g., React, Vue, or Angular apps)
# hosted on different domains to communicate with this backend API.
# `supports_credentials=True` allows sending cookies or authentication headers if needed.
CORS(app, resources={r"/*": {"origins": "*"}}, supports_credentials=True)


# ---------------------------------------------------------------------
# Root Route
# ---------------------------------------------------------------------
@app.route("/")
def hello():
    """
    Health check or root endpoint.

    Returns
    -------
    str
        A simple message confirming that the Flask app is running.

    Example
    -------
    GET /
    → "Hello from Cloud Run!"
    """
    return "Hello from Cloud Run!"


# ---------------------------------------------------------------------
# Donation Submission Route
# ---------------------------------------------------------------------
@app.route("/submit", methods=["POST", "OPTIONS"])
def submit():
    """
    Handle donation submission requests.

    Supports both:
    - OPTIONS requests: For CORS preflight checks from browsers.
    - POST requests: For actual JSON payload submissions.

    Expects a JSON payload with the following fields:
    ---------------------------------------------------
    {
        "name": "<donor name>",
        "donate": "<donation amount or type>",
        "where_to": "<destination church or organization>",
        "instructions": "<optional notes or comments>"
    }

    Returns
    -------
    flask.Response
        A JSON object summarizing the received data.

    Example
    -------
    POST /submit
    Content-Type: application/json
    {
        "name": "John Doe",
        "donate": "$50",
        "where_to": "Grace Church",
        "instructions": "Please allocate to youth fund."
    }

    Response:
    {
        "message": "Received: John Doe donating $50 to Grace Church. Notes: Please allocate to youth fund."
    }
    """

    # Handle CORS preflight request (sent automatically by browsers before a POST)
    if request.method == "OPTIONS":
        # A successful preflight response has no content but must return a 200 status
        return '', 200

    # Parse JSON payload from the request body
    # `force=True` ensures JSON is parsed even if the request lacks the correct content-type header
    data = request.get_json(force=True)

    # Extract expected fields from the payload
    name = data.get("name")
    donate = data.get("donate")
    where_to = data.get("where_to")
    instructions = data.get("instructions")

    # Construct and return a JSON confirmation message
    return jsonify({
        "message": f"Received: {name} donating {donate} to {where_to}. Notes: {instructions}"
    })


# ---------------------------------------------------------------------
# Entry Point
# ---------------------------------------------------------------------
if __name__ == "__main__":
    """
    Application entry point.

    When running locally, this block ensures Flask starts on the correct port.
    In Cloud Run, the `PORT` environment variable is automatically provided.

    Host and Port:
    --------------
    - host='0.0.0.0' allows the app to accept external requests.
    - port defaults to 8080 if not set by the environment.
    """

    # Retrieve port from environment or use 8080 by default
    port = int(os.environ.get("PORT", 8080))

    # Start the Flask development server
    app.run(host="0.0.0.0", port=port)
