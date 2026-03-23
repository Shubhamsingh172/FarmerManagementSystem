from flask import Blueprint, render_template, request, session, redirect, url_for
import sqlite3

auth = Blueprint('auth', __name__)

# Home page
@auth.route('/')
def home():
    return render_template('index.html')


# Form submit
@auth.route('/register', methods=['POST'])
def register():
    name = request.form['name']
    village = request.form['village']
    phone = request.form['phone']

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    from flask import session

    cursor.execute(
    "INSERT INTO farmers (user, name, village, phone) VALUES (?, ?, ?, ?)",
    (session['user'], name, village, phone))

    conn.commit()
    conn.close()

    return "Farmer Registered Successfully ✅"

@auth.route('/farmers', methods=['GET', 'POST'])
def farmers():
    if 'user' not in session:
        return redirect('/login')

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    # 👉 Form submit hua toh insert kar
    if request.method == 'POST':
        name = request.form['name']
        village = request.form['village']
        phone = request.form['phone']

        cursor.execute(
            "INSERT INTO farmers (user, name, village, phone) VALUES (?, ?, ?, ?)",
            (session['user'], name, village, phone)
        )
        conn.commit()

    # 👉 Sirf logged-in user ka data fetch
    cursor.execute(
        "SELECT * FROM farmers WHERE user=?",
        (session['user'],)
    )
    data = cursor.fetchall()

    conn.close()

    return render_template('farmers.html', farmers=data)

@auth.route('/edit/<int:id>')
def edit(id):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM farmers WHERE id=?", (id,))
    farmer = cursor.fetchone()

    conn.close()

    return render_template('edit.html', farmer=farmer)

@auth.route('/update/<int:id>', methods=['POST'])
def update(id):
    name = request.form['name']
    village = request.form['village']
    phone = request.form['phone']

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE farmers 
        SET name=?, village=?, phone=? 
        WHERE id=?
    """, (name, village, phone, id))

    conn.commit()
    conn.close()

    return "Updated Successfully ✏️"

@auth.route('/register_user')
def register_user():
    return render_template('register.html')

@auth.route('/register_user', methods=['POST'])
def register_user_post():
    name = request.form['name']
    email = request.form['email']
    password = request.form['password']
    role = request.form['role']

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO users (name, email, password, role) VALUES (?, ?, ?, ?)",
        (name, email, password, role)
    )

    conn.commit()
    conn.close()

    return redirect('/login')

@auth.route('/login')
def login():
    return render_template('login.html')


from flask import session, redirect, url_for

@auth.route('/login', methods=['POST'])
def login_post():
    name = request.form['name']
    password = request.form['password']
    role = request.form['role']

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE name=? AND password=? AND role=?",
        (name, password, role)
    )

    user = cursor.fetchone()
    conn.close()

    if user:
        session['user'] = user[1]   # name
        session['role'] = user[4]   # role

        if role == 'admin':
            return redirect('/admin_dashboard')
        else:
            return redirect('/farmer_dashboard')
    else:
        return "Invalid Credentials ❌"

@auth.route('/admin_dashboard')
def admin_dashboard():
    if 'user' not in session or session['role'] != 'admin':
        return redirect('/login')

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM farmers")
    data = cursor.fetchall()

    conn.close()

    return render_template('admin.html', farmers=data)

@auth.route('/farmer_dashboard')
def farmer_dashboard():
    if 'user' not in session or session['role'] != 'farmer':
        return redirect('/login')

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    # 👉 USER KI INFO LAO (NOT farmers table)
    cursor.execute(
        "SELECT * FROM users WHERE name=?",
        (session['user'],)
    )
    user = cursor.fetchone()

    conn.close()

    return render_template('farmers.html', user=user)

@auth.route('/delete/<int:id>')
def delete(id):
    if session.get('role') != 'admin':
        return "Unauthorized ❌"

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("DELETE FROM farmers WHERE id=?", (id,))
    conn.commit()
    conn.close()

    return redirect('/admin_dashboard')

@auth.route('/logout')
def logout():
    session.clear()
    return redirect('/login')

@auth.route('/add_crop')
def add_crop():
    return "<h2>Add Crop Page 🌾 (Coming Soon)</h2>"

@auth.route('/add_expense')
def add_expense():
    return "<h2>Add Expense Page 💸 (Coming Soon)</h2>"

@auth.route('/finance')
def finance():
    return "<h2>Finance Page 💰 (Coming Soon)</h2>"

@auth.route('/reports')
def reports():
    return "<h2>Reports Page 📊 (Coming Soon)</h2>"