from flask import *

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/pg2')
def goToPage2():
    return render_template('page2.html')

if __name__ == '__main__':
    app.run(debug=True)