from flask import Flask
app = Flask(__name__)

@app.route('/')
def index():
    return 'Hello, World!'

@app.route('/about')
def about():
    return 'this is about'

@app.route('/contact')
def contact():
    return 'this is contact'

app.run(debug=True)