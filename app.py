from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Login Page
@app.route('/')
def login():
    return render_template('login.html')

# Handle Farmer Login
@app.route('/farmer_login', methods=['POST'])
def farmer_login():
    username = request.form['username']
    password = request.form['password']

    # Simple example check
    if username == "farmer" and password == "1234":
        return redirect(url_for('dashboard'))
    else:
        return "Invalid Login"

# Dashboard Page
@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

# Feature Pages
@app.route('/weather')
def weather():
    return render_template('weather.html')

@app.route('/crop')
def crop():
    return render_template('crop.html')

@app.route('/market')
def market():
    return render_template('market.html')

@app.route('/fertilizer')
def fertilizer():
    return render_template('fertilizer.html')

@app.route('/pest')
def pest():
    return render_template('pest.html')

@app.route('/irrigation')
def irrigation():
    return render_template('irrigation.html')

@app.route('/schemes')
def schemes():
    return render_template('schemes.html')

@app.route('/profile')
def profile():
    return render_template('profile.html')

# Logout
@app.route('/logout')
def logout():
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)