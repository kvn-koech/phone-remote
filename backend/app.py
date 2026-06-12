from flask import Flask, request, jsonify
from flask_cors import CORS
from tv_controller import TCLTVController

app = Flask(__name__)
# Enable CORS for the React frontend
CORS(app)

# Initialize the TV controller
tv = TCLTVController()

@app.route('/api/status', methods=['GET'])
def get_status():
    return jsonify({"status": "running", "tv_connected": tv.mode != "mock", "mode": tv.mode})

@app.route('/api/command', methods=['POST'])
def send_command():
    data = request.json
    if not data or 'command' not in data:
        return jsonify({"error": "Missing 'command' in request"}), 400
    
    command = data['command']
    result = tv.send_command(command)
    return jsonify(result)

if __name__ == '__main__':
    # Run locally on port 5000
    app.run(host='0.0.0.0', port=5000, debug=True)
