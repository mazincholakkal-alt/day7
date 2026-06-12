from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Home Works"

@app.route('/students/<int:id>')
def get_student(id):
    return f"Student ID: {id}"

if __name__ == '__main__':
    app.run(debug=True)