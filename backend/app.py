
from flask import Flask, jsonify

# Create our Flask application
app = Flask(__name__)


# Home route
@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to CodeMentor!",
        "status": "Backend is running"
    })


# Start the server
if __name__ == "__main__":
    app.run(debug=True)
