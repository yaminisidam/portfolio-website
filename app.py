from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# ---------- DATABASE ----------
def get_db():
    return sqlite3.connect("tasks.db")

def init_db():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL
        )
    """)
    db.commit()
    db.close()

init_db()

# ---------- ROUTES ----------
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/tasks', methods=['GET', 'POST'])
def tasks_page():
    db = get_db()
    cursor = db.cursor()

    if request.method == 'POST':
        task = request.form['task']
        cursor.execute("INSERT INTO tasks (title) VALUES (?)", (task,))
        db.commit()
        return redirect('/tasks')

    cursor.execute("SELECT * FROM tasks")
    tasks = cursor.fetchall()
    db.close()

    return render_template('tasks.html', tasks=tasks)

@app.route('/delete/<int:task_id>')
def delete_task(task_id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    db.commit()
    db.close()
    return redirect('/tasks')

# ---------- RUN ----------
if __name__ == '__main__':
    app.run(debug=True)
