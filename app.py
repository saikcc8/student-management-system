from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Create Database
def init_db():
    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            roll TEXT,
            department TEXT
        )
    ''')
    conn.commit()
    conn.close()

init_db()


# Home Page
@app.route('/')
def index():
    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    conn.close()
    return render_template('index.html', students=students)

# Add Student
@app.route('/add', methods=['GET','POST'])
def add():
    if request.method == 'POST':
        name = request.form['name']
        roll = request.form['roll']
        department = request.form['department']

        conn = sqlite3.connect('students.db')
        cursor = conn.cursor()
        cursor.execute("INSERT INTO students (name, roll, department) VALUES (?, ?, ?)",
                       (name, roll, department))
        conn.commit()
        conn.close()
        return redirect('/')
    return render_template('add.html')

# Delete
@app.route('/delete/<int:id>')
def delete(id):
    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect('/')

# Update Student - Show Form
@app.route('/update/<int:id>', methods=['GET', 'POST'])
def update(id):
    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()

    if request.method == 'POST':
        name = request.form['name']
        roll = request.form['roll']
        department = request.form['department']

        cursor.execute("""
            UPDATE students
            SET name=?, roll=?, department=?
            WHERE id=?
        """, (name, roll, department, id))

        conn.commit()
        conn.close()
        return redirect('/')

    # GET request - fetch student data
    cursor.execute("SELECT * FROM students WHERE id=?", (id,))
    student = cursor.fetchone()
    conn.close()

    return render_template('update.html', student=student)

if __name__ == '__main__':
    app.run(debug=True)