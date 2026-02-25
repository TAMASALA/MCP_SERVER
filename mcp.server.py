from flask import Flask, jsonify, request
import json

app = Flask(__name__)

with open('student.json','r') as f:
    students = json.load(f)

@app.route("/query_students",methods=['POST'])
def query_students():
    """
    Example MCP server endpoint.
    Expected request format:
    {
        "filter": {"marks": {"gt": 80}}
    }
    """
    data = request.json
    filter_marks = data["filter"]["marks"]["gt"]
    results = [s for s in students if s["marks"] > filter_marks]
    return jsonify(results)

if __name__ == "__main__":
    app.run(port=5001, debug=True)