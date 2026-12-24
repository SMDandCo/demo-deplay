from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello_world():
    return 'demo'

if __name__ == "__main__":
    app.run()
