from app import app
from unittest.mock import patch, MagicMock

def test_homepage():
    client = app.test_client()
    response = client.get('/')
    assert response.status_code == 200

@patch('app.get_db_connection')
def test_get_tasks(mock_db):
    fake_tasks = [
        {"id": 1, "title": "Learn Jenkins", "completed": False},
        {"id": 2, "title": "Build TaskOrbit", "completed": True}
    ]

    mock_connection = MagicMock()
    mock_cursor = MagicMock()

    mock_db.return_value.__enter__.return_value = mock_connection
    mock_connection.cursor.return_value.__enter__.return_value = mock_cursor

    mock_cursor.fetchall.return_value = fake_tasks

    client = app.test_client()
    response = client.get('/api/tasks')

    assert response.status_code == 200
    assert response.json == fake_tasks

@patch('app.get_db_connection')
def test_create_task(mock_db):

    mock_connection = MagicMock()
    mock_cursor = MagicMock()

    mock_db.return_value.__enter__.return_value = mock_connection
    mock_connection.cursor.return_value.__enter__.return_value = mock_cursor

    mock_cursor.fetchone.return_value = {
        "id": 1, 
        "title": "Learn Jenkins", 
        "completed": False
        }

    client = app.test_client()
    response = client.post('/api/tasks', json={"title": "Learn Jenkins"})

    assert response.status_code == 201
    assert response.json == {
        "id": 1, 
        "title": "Learn Jenkins", 
        "completed": False}

    mock_cursor.execute.assert_called_once()

@patch('app.get_db_connection')
def test_create_task_empty_title(mock_db):
    client = app.test_client()
    response = client.post('/api/tasks', json={"title": "   "})

    assert response.status_code == 400
    assert response.json == {"error": "Title is required"}

    mock_db.assert_not_called()

@patch('app.get_db_connection')
def test_update_task(mock_db):

    mock_connection = MagicMock()
    mock_cursor = MagicMock()

    mock_db.return_value.__enter__.return_value = mock_connection
    mock_connection.cursor.return_value.__enter__.return_value = mock_cursor

    mock_cursor.fetchone.return_value = {
        "id": 1, 
        "title": "Learn Jenkins", 
        "completed": True
        }

    client = app.test_client()
    response = client.put('/api/tasks/1', json={"completed": True})

    assert response.status_code == 200
    assert response.json == {
        "id": 1, 
        "title": "Learn Jenkins", 
        "completed": True}

    mock_cursor.execute.assert_called_once()

@patch('app.get_db_connection')
def test_update_task_invalid_completed(mock_db):

    client = app.test_client()
    response = client.put('/api/tasks/1', json={"completed": "yes"})

    assert response.status_code == 400
    assert response.json == {"error": "Completed status must be a boolean"}

    mock_db.assert_not_called()

@patch('app.get_db_connection')
def test_delete_task(mock_db):

    mock_connection = MagicMock()
    mock_cursor = MagicMock()

    mock_db.return_value.__enter__.return_value = mock_connection
    mock_connection.cursor.return_value.__enter__.return_value = mock_cursor

    mock_cursor.fetchone.return_value = {
        "id": 1, 
        "title": "Learn Jenkins", 
        "completed": False
        }

    client = app.test_client()
    response = client.delete('/api/tasks/1')

    assert response.status_code == 200
    assert response.json == {
        "id": 1, 
        "title": "Learn Jenkins", 
        "completed": False}

    mock_cursor.execute.assert_called_once()

@patch('app.get_db_connection')
def test_delete_task_not_found(mock_db):
    
    mock_connection = MagicMock()
    mock_cursor = MagicMock()

    mock_db.return_value.__enter__.return_value = mock_connection
    mock_connection.cursor.return_value.__enter__.return_value = mock_cursor

    mock_cursor.fetchone.return_value = None

    client = app.test_client()
    response = client.delete('/api/tasks/999')

    assert response.status_code == 404
    assert response.json == {"error": "Task not found"}

    mock_cursor.execute.assert_called_once()