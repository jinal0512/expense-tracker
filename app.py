from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
import os

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'

# Initialize database
def init_db():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        name TEXT,
        email TEXT UNIQUE,
        password TEXT
    )''')
    c.execute('''CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY,
        user_id INTEGER,
        description TEXT,
        amount REAL,
        category TEXT,
        date TEXT
    )''')
    conn.commit()
    conn.close()

init_db()

# User registration
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        conn = sqlite3.connect('database.db')
        c = conn.cursor()
        try:
            c.execute("INSERT INTO users (name, email, password) VALUES (?, ?, ?)", (name, email, password))
            conn.commit()
        except sqlite3.IntegrityError:
            return "Email already exists"
        conn.close()
        return redirect(url_for('login'))
    return render_template('register.html')

# User login
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        conn = sqlite3.connect('database.db')
        c = conn.cursor()
        c.execute("SELECT id FROM users WHERE email = ? AND password = ?", (email, password))
        user = c.fetchone()
        conn.close()
        if user:
            session['user_id'] = user[0]
            return redirect(url_for('dashboard'))
        else:
            return "Invalid credentials"
    return render_template('login.html')

# Dashboard
@app.route('/dashboard', methods=['GET', 'POST'])
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    user_id = session['user_id']
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    
    if request.method == 'POST':
        description = request.form['description']
        amount = float(request.form['amount'])
        category = request.form['category']
        date = request.form['date']
        c.execute("INSERT INTO expenses (user_id, description, amount, category, date) VALUES (?, ?, ?, ?, ?)",
                  (user_id, description, amount, category, date))
        conn.commit()
    
    c.execute("SELECT date, description, category, amount FROM expenses WHERE user_id = ? ORDER BY date DESC LIMIT 5", (user_id,))
    recent_expenses = c.fetchall()
    conn.close()
    
    return render_template('dashboard.html', recent_expenses=recent_expenses)

# Expense History
@app.route('/history')
def history():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    user_id = session['user_id']
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute("SELECT date, description, category, amount FROM expenses WHERE user_id = ? ORDER BY date DESC", (user_id,))
    expenses = c.fetchall()
    conn.close()
    return render_template('history.html', expenses=expenses)

# Analytics page
@app.route('/analytics')
def analytics():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    user_id = session['user_id']
    conn = sqlite3.connect('database.db')
    c = conn.cursor()

    # Fetch expenses by category
    c.execute("SELECT category, SUM(amount) FROM expenses WHERE user_id = ? GROUP BY category", (user_id,))
    category_data = c.fetchall()

    # Fetch expenses over time (date-based)
    c.execute("SELECT date, SUM(amount) FROM expenses WHERE user_id = ? GROUP BY date ORDER BY date", (user_id,))
    time_data = c.fetchall()

    conn.close()

    # Prepare the data for charts
    category_labels = [x[0] for x in category_data]
    category_values = [x[1] for x in category_data]
    time_labels = [x[0] for x in time_data]
    time_values = [x[1] for x in time_data]

    return render_template('analytics.html',
                           category_labels=category_labels,
                           category_values=category_values,
                           time_labels=time_labels,
                           time_values=time_values)


# Logout
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

# Home redirects to login
@app.route('/')
def home():
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)

