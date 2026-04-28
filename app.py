from flask import Flask, render_template, request, redirect, session
import sqlite3
import os

app = Flask(__name__)
app.secret_key = "secret123"

# ================= DATABASE INIT =================
def init_db():
    conn = sqlite3.connect("database.db")

    conn.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        name TEXT,
        password TEXT
    )
    """)

    conn.execute("""
    CREATE TABLE IF NOT EXISTS appointments (
        id INTEGER PRIMARY KEY,
        user_id INTEGER,
        doctor TEXT,
        queue INTEGER
    )
    """)

    conn.execute("""
    CREATE TABLE IF NOT EXISTS admin (
        id INTEGER PRIMARY KEY,
        username TEXT,
        password TEXT
    )
    """)

    # Insert admin only once
    admin = conn.execute("SELECT * FROM admin").fetchone()
    if not admin:
        conn.execute("INSERT INTO admin (username, password) VALUES ('admin','admin123')")

    conn.commit()
    conn.close()

# Run DB setup
init_db()


def get_db():
    return sqlite3.connect("database.db")


# ================= AI WAIT TIME =================
def predict_wait_time(queue):
    return queue * 10


# ================= HOME =================
@app.route('/')
def home():
    return render_template('index.html')


# ================= REGISTER =================
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        password = request.form['password']

        conn = get_db()
        conn.execute("INSERT INTO users (name, password) VALUES (?, ?)", (name, password))
        conn.commit()
        conn.close()

        return redirect('/login')

    return render_template('register.html')


# ================= LOGIN =================
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        name = request.form['name']
        password = request.form['password']

        conn = get_db()
        user = conn.execute(
            "SELECT * FROM users WHERE name=? AND password=?",
            (name, password)
        ).fetchone()
        conn.close()

        if user:
            session['user_id'] = user[0]
            session['user_name'] = user[1]
            return redirect('/dashboard')

    return render_template('login.html')


# ================= LOGOUT =================
@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')


# ================= DASHBOARD =================
@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect('/login')

    conn = get_db()

    rows = conn.execute(
        "SELECT doctor, queue FROM appointments WHERE user_id=?",
        (session['user_id'],)
    ).fetchall()

    conn.close()

    data = []
    for r in rows:
        wait = predict_wait_time(r[1])
        data.append((r[0], r[1], wait))

    return render_template('dashboard.html', data=data, name=session['user_name'])


# ================= BOOK =================
@app.route('/book', methods=['GET', 'POST'])
def book():
    if 'user_id' not in session:
        return redirect('/login')

    if request.method == 'POST':
        doctor = request.form['doctor']

        conn = get_db()

        count = conn.execute(
            "SELECT COUNT(*) FROM appointments WHERE doctor=?",
            (doctor,)
        ).fetchone()[0]

        queue = count + 1

        conn.execute(
            "INSERT INTO appointments (user_id, doctor, queue) VALUES (?, ?, ?)",
            (session['user_id'], doctor, queue)
        )

        conn.commit()
        conn.close()

        return redirect('/dashboard')

    return render_template('book.html')


# ================= ADMIN LOGIN =================
@app.route('/admin', methods=['GET', 'POST'])
def admin():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = get_db()
        admin = conn.execute(
            "SELECT * FROM admin WHERE username=? AND password=?",
            (username, password)
        ).fetchone()
        conn.close()

        if admin:
            session['admin'] = True
            return redirect('/admin_dashboard')

    return render_template('admin_login.html')


# ================= DELETE =================
@app.route('/delete/<int:id>')
def delete(id):
    conn = get_db()
    conn.execute("DELETE FROM appointments WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect('/admin_dashboard')


# ================= ADMIN DASHBOARD =================
@app.route('/admin_dashboard')
def admin_dashboard():
    if 'admin' not in session:
        return redirect('/admin')

    conn = get_db()

    users = conn.execute("SELECT * FROM users").fetchall()
    appointments = conn.execute("SELECT * FROM appointments").fetchall()

    total_users = len(users)
    total_appointments = len(appointments)

    # CHART DATA
    doctor_data = conn.execute("""
        SELECT doctor, COUNT(*) FROM appointments GROUP BY doctor
    """).fetchall()

    doctor_names = [d[0] for d in doctor_data]
    doctor_counts = [d[1] for d in doctor_data]

    conn.close()

    return render_template(
        'admin_dashboard.html',
        users=users,
        appointments=appointments,
        total_users=total_users,
        total_appointments=total_appointments,
        doctor_names=doctor_names,
        doctor_counts=doctor_counts
    )


# ================= RUN =================
if __name__ == "__main__":
    app.run(debug=True)