from flask import Flask, jsonify

app = Flask(__name__)

students = [
    {
        "id": 1,
        "name": "James",
        "age": 20,
        "college": "ABC College",
        "branch": "Computer Science"
    },
    {
        "id": 2,
        "name": "Mazin",
        "age": 19,
        "college": "XYZ College",
        "branch": "Information Technology"
    },
    {
        "id": 3,
        "name": "Aisha",
        "age": 21,
        "college": "National College",
        "branch": "Electronics"
    },
    {
        "id": 4,
        "name": "Rahul",
        "age": 22,
        "college": "Engineering Institute",
        "branch": "Mechanical"
    },
    {
        "id": 5,
        "name": "Sneha",
        "age": 20,
        "college": "City College",
        "branch": "Civil"
    }
]

@app.route('/students', methods=['GET'])
def get_students():
    return jsonify(students)

if __name__ == '__main__':
    app.run(debug=True)