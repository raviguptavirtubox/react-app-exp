from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Enable CORS for communication with React

@app.route('/calculate', methods=['POST'])
def calculate():
    data = request.get_json()
    number = int(data['number'])
    operation = data['operation'].strip().lower()

    if operation == 'add':
        result = number * number + number  # x^2 + x
        return jsonify({'result': result})
    else:
        return jsonify({'error': 'Invalid operation'}), 400

if __name__ == '__main__':
    app.run(debug=True)
