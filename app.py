from flask import Flask, request, jsonify, render_template
from models import Task
import logging

app = Flask(__name__)

# Configure logging
logging.basicConfig(level=logging.INFO)
app.logger.setLevel(logging.INFO)

# Routes
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/add')
def add_task_page():
    return render_template('add.html')

# API Endpoints
@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    tasks = Task.get_all()
    return jsonify([{'id': t.id, 'title': t.title, 'description': t.description, 'due_date': t.due_date, 'status': t.status} for t in tasks])

@app.route('/api/tasks', methods=['POST'])
def create_task():
    data = request.get_json()
    task = Task(title=data.get('title'), description=data.get('description'), due_date=data.get('due_date'), status=data.get('status', 'pending'))
    task.save()
    return jsonify({'id': task.id, 'message': 'Task created'}), 201

@app.route('/api/tasks/<int:task_id>', methods=['GET'])
def get_task(task_id):
    task = Task.get_by_id(task_id)
    if task:
        return jsonify({'id': task.id, 'title': task.title, 'description': task.description, 'due_date': task.due_date, 'status': task.status})
    return jsonify({'error': 'Task not found'}), 404

@app.route('/api/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    task = Task.get_by_id(task_id)
    if not task:
        return jsonify({'error': 'Task not found'}), 404
    data = request.get_json()
    task.title = data.get('title', task.title)
    task.description = data.get('description', task.description)
    task.due_date = data.get('due_date', task.due_date)
    task.status = data.get('status', task.status)
    task.save()
    return jsonify({'message': 'Task updated'})

@app.route('/api/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    task = Task.get_by_id(task_id)
    if not task:
        return jsonify({'error': 'Task not found'}), 404
    task.delete()
    return jsonify({'message': 'Task deleted'})

if __name__ == '__main__':
    Task.init_db()
    app.run(debug=True)