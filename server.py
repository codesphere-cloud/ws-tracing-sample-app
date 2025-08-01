import time
from datetime import datetime
from flask import Flask, request, jsonify, abort
import os

server = os.environ.get('CS_SERVER')

# Initialize the Flask application
app = Flask(__name__)

@app.route('/', defaults={'path': ''}, methods=['GET', 'POST', 'PUT', 'DELETE'])
@app.route('/<path:path>', methods=['GET', 'POST', 'PUT', 'DELETE'])
def catch_all(path):
    """
    Handles all HTTP methods (GET, POST, PUT, DELETE) on any arbitrary path.
    Supports optional 'status' and 'delay' query parameters.

    Args:
        path (str): The requested path.

    Returns:
        flask.Response: A JSON response with the request details,
                        an optional custom status code, and an optional delay.
    """
    # Default status code is 200 OK
    response_status = 200
    # Default delay is 0 milliseconds
    response_delay_ms = 0

    status_param = request.args.get('status')
    if status_param:
        try:
            status_code = int(status_param)
            if 100 <= status_code <= 599:
                response_status = status_code
            else:
              return jsonify({"error": "Invalid HTTP status code provided. Must be between 100 and 599."}), 400
        except ValueError:
            return jsonify({"error": "Invalid 'status' parameter. Must be an integer."}), 400

    delay_param = request.args.get('delay')
    if delay_param:
        try:
            # Attempt to convert delay parameter to an integer
            delay_ms = int(delay_param)
            if delay_ms >= 0:
                response_delay_ms = delay_ms
            else:
                return jsonify({"error": "Invalid 'delay' parameter. Must be a non-negative integer."}), 400
        except ValueError:
            return jsonify({"error": "Invalid 'delay' parameter. Must be an integer."}), 400

    if response_delay_ms > 0:
        time.sleep(response_delay_ms / 1000.0)

    # Prepare the response data
    response_data = {
        "server": server,
        "method": request.method,
        "path": f"/{path}",
        "query_parameters": request.args,
        "headers": dict(request.headers),
        "status_code_returned": response_status,
        "timestamp": datetime.now().isoformat(),
        "delay_applied_ms": response_delay_ms
    }

    # Return the JSON response with the determined status code
    return jsonify(response_data), response_status

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000)

