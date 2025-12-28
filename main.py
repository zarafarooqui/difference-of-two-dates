from flask import Flask, render_template, request
from datetime import date

app = Flask(__name__)

class Date:
    def __init__(self, d, m, y):
        self.d = d
        self.m = m
        self.y = y

monthdays = [31, 28, 31, 30, 31, 30]  # Example month days

@app.route('/')
def index():
    today = date.today()
    current_date = Date(today.day, today.month, today.year)
    return render_template('index.html', date=current_date, monthdays=monthdays)

@app.route('/user', methods=['POST'])
def user():
    username = request.form.get('username')
    return f"Welcome, {username}!"

if __name__ == '__main__':
    app.run(debug=True)