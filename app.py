import os
from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# SECURITY: Use environment variable for the DB connection [cite: 18, 20]
# Railway automatically provides DATABASE_URL when you provision a database.
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///local.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Database Schema [cite: 44]
class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.String(200), nullable=False)

# Initialize database tables
with app.app_context():
    db.create_all()

@app.route('/')
def index():
    tasks = Task.query.all() # READ [cite: 24]
    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['POST'])
def add_task():
    task_content = request.form.get('content')
    if task_content:
        new_task = Task(content=task_content)
        db.session.add(new_task) # CREATE [cite: 24]
        db.session.commit()
    return redirect(url_for('index'))

@app.route('/delete/<int:id>')
def delete_task(id):
    task_to_delete = Task.query.get_or_404(id)
    db.session.delete(task_to_delete) # DELETE [cite: 24]
    db.session.commit()
    return redirect(url_for('index'))

if __name__ == "__main__":
    # Get port from environment variable, default to 5000 for local testing
    port = int(os.environ.get("PORT", 5000))
    # '0.0.0.0' is required to allow external access on Railway
    app.run(host='0.0.0.0', port=port)