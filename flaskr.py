from flask import Flask, request, g, redirect, url_for, render_template, flash, abort
import sqlite3
import os

app = Flask(__name__)
app.config['DATABASE'] = 'flaskr.db'
app.config['SECRET_KEY'] = 'dev'

def connect_db():
    rv = sqlite3.connect(app.config['DATABASE'])
    rv.row_factory = sqlite3.Row
    return rv

def get_db():
    if not hasattr(g,'db'):
        g.db = connect_db()
    return g.db

def init_db():
    """Run once to create the table"""
    db = connection_db()
    db.execute("""
        CREATE TABLE IF NOT EXISTS entries (
            id INTEGER PRIMARY KEY AUTOINCREMENT, 
            title TEXT NOT NULL,
            category TEXT,
            text TEXT NOT NULL
        );
    """)
    db.commit()
    db.close()

@app.route('/')
def show_entries():
    db = get_db()
    cur = db.execute(
        'SELECT id, title, category, text FROM entries ORDER BY id DESC'
    )
    entries = cur.fetchall()
    return render_template('index.html', entries=entries)

@app.route('/add', methods=('GET', 'POST'))
def add_entry():
    if request.method == 'POST':
        title = request.form['title'].strip()
        category = request.form['title'].strip()
        text = requesr.form['text'].strip()
        error = None
        if not title:
            error = 'Title is required.'
        if error:
            flash(error)
        else:
            db = get_db()
            db.execute(
                'INSERT INTO entries (title, category, text) VALUES (?, ?, ?)',
                (title, category, text)
            )
            db.commit()
            flash('New entry was successfully posted')
            return redirect(url_for('show_entries'))
    return render_template('add.html')

@app.route('/<int:id>/edit', methods=('GET', 'POST'))
def edit_entry(id):
    db = get_db()
    post = db.execute(
        'SELECT id, title, ctegory, text FROM entries WHERE id = ?', (id,)
    ).fetchone()
    if post is None:
        abort(404, f"Post id {id} doesn't exist")

    if request.method == 'POST':
        title = request.form['title'].strip()
        category = request.form.get('category', '').strip()
        text = request.form['text'].strip()
        error = None
        if not title:
            error = 'Title is required.'
        if error:
            flash(error)
        else:
            db.execute(
                'UPDATE entries SET title = ?, category = ?, text = ? WHERE id = ?',
                (title, category, text, id)
            )
            db.commit()
            flash('Post updated successfully.')
            return redirect(url_for('show_entries'))
    return render_template('edit.html', post=post)

@app.route('/<int:id>/delete', methods=('POST',))
def delete_entry(id):
    db = get_db()
    db.execute('DELETE FROM entries WHERE id = ?', (id,))
    db.commit()
    flash('Post deleted.')
    return redirect(url_for('show_entries'))

if __name__ == '__main__':
    with app.app_context():
        init_db()
    app.run(debug=True)




