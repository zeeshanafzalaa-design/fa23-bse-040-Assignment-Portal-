"""Local report receiver. Run on the host (outside Docker): python receiver.py"""
import json
import os
from datetime import datetime

from flask import Flask, jsonify, request

app = Flask(__name__)
OUT = "received_reports"


@app.route("/report", methods=["POST"])
def report():
    data = request.get_json(force=True)
    os.makedirs(OUT, exist_ok=True)
    name = f"report_build{data.get('build_number', 'x')}_{datetime.now():%H%M%S}.json"
    with open(os.path.join(OUT, name), "w") as f:
        json.dump(data, f, indent=2)
    print(f"\n=== REPORT RECEIVED: {name} ===\n{json.dumps(data, indent=2)}", flush=True)
    return jsonify(status="received", file=name), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
