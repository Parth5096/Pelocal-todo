import pytest
import json
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from app import app
from models import Task

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        Task.init_db()
        # Clear the database for clean tests
        db = Task.get_db()
        db.execute('DELETE FROM tasks')
        db.commit()
        yield client

def test_get_tasks_empty(client):
    response = client.get('/api/tasks')
    assert response.status_code == 200
    assert response.get_json() == []

def test_create_task(client):
    data = {'title': 'Test Task', 'description': 'Test Description', 'due_date': '2023-12-31', 'status': 'pending'}
    response = client.post('/api/tasks', data=json.dumps(data), content_type='application/json')
    assert response.status_code == 201
    result = response.get_json()
    assert 'id' in result
    assert result['message'] == 'Task created'

def test_get_task(client):
    # First create a task
    data = {'title': 'Test Task', 'description': 'Test Description'}
    response = client.post('/api/tasks', data=json.dumps(data), content_type='application/json')
    task_id = response.get_json()['id']

    # Now get it
    response = client.get(f'/api/tasks/{task_id}')
    assert response.status_code == 200
    task = response.get_json()
    assert task['title'] == 'Test Task'

def test_update_task(client):
    # Create task
    data = {'title': 'Test Task'}
    response = client.post('/api/tasks', data=json.dumps(data), content_type='application/json')
    task_id = response.get_json()['id']

    # Update
    update_data = {'title': 'Updated Task', 'status': 'completed'}
    response = client.put(f'/api/tasks/{task_id}', data=json.dumps(update_data), content_type='application/json')
    assert response.status_code == 200

    # Verify
    response = client.get(f'/api/tasks/{task_id}')
    task = response.get_json()
    assert task['title'] == 'Updated Task'
    assert task['status'] == 'completed'

def test_delete_task(client):
    # Create task
    data = {'title': 'Test Task'}
    response = client.post('/api/tasks', data=json.dumps(data), content_type='application/json')
    task_id = response.get_json()['id']

    # Delete
    response = client.delete(f'/api/tasks/{task_id}')
    assert response.status_code == 200

    # Verify deleted
    response = client.get(f'/api/tasks/{task_id}')
    assert response.status_code == 404