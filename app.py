# app.py

# Imports
from flask import Flask, jsonify
import datetime
import requests
import os # We'll use this for the port

# Initialize Flask app
app = Flask(__name__)

# Main endpoint for the profile
@app.route('/me', methods=['GET'])
def get_my_profile():

    # Fetching a cat fact, with error handling
    cat_fact = "Could not retrieve a cat fact at this time." # Fallback message
    try:
        # 5 second timeout to prevent the app from hanging
        response = requests.get('https://catfact.ninja/fact', timeout=5)
        response.raise_for_status()  # This will raise an error for bad responses (4xx or 5xx)
        cat_fact = response.json()['fact']
    except requests.exceptions.RequestException as e:
        # Log the error to the console for debugging
        print(f"Error fetching cat fact: {e}")

    # Your profile data
    profile_data = {
        "status": "success",
        "user": {
            "email": "aowusuansah156@gmail.com",  
            "name": "Asenso Owusu Ansah",           
            "stack": "Python/Flask"
        },
        # Get current time in UTC and format it
        "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "fact": cat_fact
    }

    # Return the data as JSON
    return jsonify(profile_data)


if __name__ == '__main__':
    # The host='0.0.0.0' makes it accessible from your network
    # The port is read from an environment variable, common for hosting platforms
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)