from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')
@app.route('/about')
def about():
    return render_template('about.html')
@app.route('/tech')
def tech():
    return render_template('tech.html')
@app.route('/how')
def how():
    return render_template('how.html')
if __name__ == '__main__':
    app.run(debug=True)