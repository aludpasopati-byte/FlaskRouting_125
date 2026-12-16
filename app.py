from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('login.html')
 

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'GET':
        return render_template('login.html')

    username = request.form.get('username')
    password = request.form.get('password')

    if username == 'admin' and password == '12345':
        return render_template('hasil.html', status='berhasil', username=username)
    return render_template('hasil.html', status='gagal', username=username)


if __name__ == '__main__':
    app.run(debug=True)