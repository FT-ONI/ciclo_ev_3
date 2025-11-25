from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Hola Mundo - Evaluación 3"

@app.route('/suma/<int:a>/<int:b>')
def suma(a, b):
    return str(a + b)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)