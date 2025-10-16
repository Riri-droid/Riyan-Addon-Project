from flask import Flask, render_template, request, redirect, url_for
import json
import os

app = Flask(__name__)

# File to store tasks
TASKS_FILE = 'tasks.json'

def load_tasks():
    """Load tasks from JSON file."""
    if os.path.exists(TASKS_FILE):
        try:
            with open(TASKS_FILE, 'r') as f:
                return json.load(f)
        except:
            return []
    return []

def save_tasks(tasks):
    """Save tasks to JSON file."""
    with open(TASKS_FILE, 'w') as f:
        json.dump(tasks, f, indent=4)

@app.route('/')
def index():
    """Display all tasks."""
    tasks = load_tasks()
    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['POST'])
def add_task():
    """Add a new task."""
    task_content = request.form.get('task')
    
    if task_content and task_content.strip():
        tasks = load_tasks()
        
        # Generate new task ID
        if tasks:
            new_id = max(task['id'] for task in tasks) + 1
        else:
            new_id = 1
        
        # Create new task
        new_task = {
            'id': new_id,
            'content': task_content.strip()
        }
        
        tasks.append(new_task)
        save_tasks(tasks)
    
    return redirect(url_for('index'))

@app.route('/delete/<int:task_id>')
def delete_task(task_id):
    """Delete a task by ID."""
    tasks = load_tasks()
    tasks = [task for task in tasks if task['id'] != task_id]
    save_tasks(tasks)
    
    return redirect(url_for('index'))

@app.route('/clear')
def clear_all():
    """Clear all tasks."""
    save_tasks([])
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, port=5001)
