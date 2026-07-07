# Import Flask to create the web server
from flask import Flask, render_template, request

# Import SocketIO for real-time communication
from flask_socketio import SocketIO, emit

# Create Flask app
app = Flask(__name__)

# Connect Flask with SocketIO
socketio = SocketIO(app, cors_allowed_origins="*")


# Show the chat page
@app.route("/")
def index():
    return render_template("index.html")


# This runs when a browser sends a message
@socketio.on("chat_message")
def handle_chat_message(message):
    # request.sid is the unique ID of the browser that sent the message
    data = {
        "text": message,
        "sender_id": request.sid
    }

    # Send the message to all connected browsers
    emit("chat_message", data, broadcast=True)


# Start the server
if __name__ == "__main__":
    socketio.run(app, host="0.0.0.0", port=5000, debug=True)