import os
import socket
from flask import Flask, jsonify, request

app = Flask(__name__)

APP_VERSION = "1.0.0"
MESSAGE = "Python DevOps Demo App!"


@app.route('/', methods=['GET', 'POST'])
def home():
    login_message = ''

    if request.method == 'POST':
        username = request.form.get('username', '')
        password = request.form.get('password', '')

        if not username.strip() or not password:
            login_message = 'Please enter username and password.'
        elif username == 'admin' and password == 'admin123':
            login_message = 'Login successful!'
        else:
            login_message = 'Invalid username or password.'

    return f'''<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>Loksai ETA</title>
</head>
<body>

    <h1>{MESSAGE}</h1>
    <h2>Loksai ETA</h2>

    <hr>

    <h2>Login Page</h2>

    <form method="POST">

        <label for="username">Username:</label>
        <input type="text" id="username" name="username" required>

        <br><br>

        <label for="password">Password:</label>
        <input type="password" id="password" name="password" required>

        <br><br>

        <button type="submit">Login</button>

    </form>

    <p>{login_message}</p>

    <hr>

    <h3>Application Version: {APP_VERSION}</h3>
    <p>Build: {os.getenv('BUILD_VERSION', 'local')}</p>

</body>
</html>'''


@app.route('/health')
def health():
    return jsonify(status='ok')


@app.route('/api/version')
def version():
    return jsonify(
        version=APP_VERSION,
        build=os.getenv('BUILD_VERSION', 'local'),
        hostname=socket.gethostname()
    )


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=8080)