from flask import Flask
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def home():
    return "Welcome to the Sample Time App!"

@app.route('/time')
def get_time():
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return f"The current time is: {current_time}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
