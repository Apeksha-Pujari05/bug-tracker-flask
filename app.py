from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)
DB_NAME = 'bugs.db'

# Initialize database
def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS bugs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            priority TEXT NOT NULL,
            status TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def index():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM bugs")
    bugs = cursor.fetchall()
    conn.close()
    return render_template('index.html', bugs=bugs)

@app.route('/add', methods=['POST'])
def add_bug():
    title = request.form['title']
    description = request.form['description']
    priority = request.form['priority']
    status = 'Open'

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO bugs (title, description, priority, status) VALUES (?, ?, ?, ?)",
                   (title, description, priority, status))
    conn.commit()
    conn.close()
    return redirect('/')

@app.route('/update/<int:bug_id>/<new_status>')
def update_bug(bug_id, new_status):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("UPDATE bugs SET status=? WHERE id=?", (new_status, bug_id))
    conn.commit()
    conn.close()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
