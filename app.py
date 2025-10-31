import sqlite3
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, abort

app = Flask(__name__)
app.config['SECRET_KEY'] ='ajakflajeiwjfae12'

def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn
def get_course(course_id: int):
    conn = get_db_connection()
    course = conn.execute(
        'SELECT * FROM courses WHERE id = ?',
        (course_id,)).fetchone()
    conn.close()
    if course is None:
        abort(404)
    return course
#creating posts
@app.route('/create/', methods=('GET', 'POST'))
def create():
    if request.method == 'POST':
        course_name = request.form['name']
        dept = request.form['department']
        teach = request.form['teacher']
        sem = request.form['semester']
        desc = request.form['description']

        if not all ([course_name, dept, teach, sem, desc]):
            flash("All fields are required!")
        else:
            conn = get_db_connection()
            conn.execute('INSERT INTO courses (name, department, teacher, semester, description) VALUES (?, ?, ?, ?, ?)',
                         (course_name, dept, teach, sem, desc))
            conn.commit()
            conn.close()
            return redirect(url_for('index'))   # <-- was add_course
            
    return render_template('create.html')

#editing posts
@app.route('/<int:id>/edit/', methods=('GET', 'POST'))
def edit(id):
    course = get_course(id)

    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        dept = request.form.get('department', '').strip()
        teacher = request.form.get('teacher', '').strip()
        semester = request.form.get('semester', '').strip()
        desc = request.form.get('description', '').strip()

        if not all([name, dept, teacher, semester, desc]):
            flash("All fields are required.", "error")
        else:
            conn = get_db_connection()
            conn.execute(
                'UPDATE courses SET name=?, department=?, teacher=?, semester=?, description=? '
                'WHERE id=?',
                (name, dept, teacher, semester, desc, id)
            )
            conn.commit()
            conn.close()
            return redirect(url_for('index'))

    return render_template('edit.html', course=course)
@app.route('/<int:id>/delete/', methods=('POST',))
def delete_course(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM courses WHERE id=?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

@app.route('/')
def index():
    conn = get_db_connection()
    courses = conn.execute('SELECT * FROM courses').fetchall()
    conn.close()
    return render_template('index.html', courses=courses)

app.run(debug=True)