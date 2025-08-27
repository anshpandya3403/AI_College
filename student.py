from flask import Flask, render_template, request, jsonify
import requests


app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/check', methods=['POST'])
def check_eligibility():
    student_id = request.form['student_id']
    url = 'http://localhost:3000/check_eligibility?student_id=' + student_id
    response = requests.get(url)
    data = response.json()
    return jsonify(data)


if __name__ == '__main__':
    app.run(debug=True)