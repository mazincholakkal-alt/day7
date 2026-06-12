from flask import Flask, request, jsonify

print("THIS IS APP3.PY")

app = Flask(__name__)

@app.route('/')
def home():
    return "Flask is working!"

@app.route('/add-student', methods=['POST'])
def add_student():
    student = request.get_json()
    return jsonify({
        "message": "Student Added Successfully"
    })

if __name__ == '__main__':
    app.run(debug=True)