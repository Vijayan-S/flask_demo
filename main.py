import os

from dotenv import load_dotenv
from flask import *

load_dotenv()

# from flask_ngrok import run_with_ngrok
app = Flask(__name__)
# run_with_ngrok(app)  # Start ngrok when app is run

ADMIN_EMAIL = os.environ.get('ADMIN_EMAIL')
ADMIN_PASSWORD = os.environ.get('ADMIN_PASSWORD')


@app.route('/')
def first():
    return render_template('index.html')


@app.route('/login',methods=['POST'])
def login():
    uname=request.form['unmae']
    email=request.form['email']
    password=request.form['password']
    if email==ADMIN_EMAIL and password==ADMIN_PASSWORD:
        return render_template('admin.html',data=email)
    else:
        return 'login failed'




if __name__ == '__main__':
    # run() method of Flask class runs the application
    # on the local development server.
    app.run(debug=True)
