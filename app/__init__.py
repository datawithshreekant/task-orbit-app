from flask import Flask, jsonify, request, render_template
from .db import get_db_connection
from psycopg.rows import dict_row
app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route("/api/tasks", methods=["POST"])
def create_task():
    data = request.get_json()

    title = data.get("title") if data else None

    if not title or not title.strip():
        return jsonify({"error": "Title is required"}), 400

    with get_db_connection() as connection:
        with connection.cursor(row_factory=dict_row) as cursor:
            cursor.execute(
                """
                INSERT INTO tasks (title)
                VALUES (%s)
                RETURNING id, title, completed;
                """,
                (title.strip(),)
            )

            task = cursor.fetchone()

    return jsonify(task), 201

@app.route("/api/tasks", methods=["GET"])
def get_tasks():
    with get_db_connection() as connection:
        with connection.cursor(row_factory=dict_row) as cursor:
            cursor.execute("SELECT id, title, completed FROM tasks ORDER BY id;")
            tasks = cursor.fetchall()

    return jsonify(tasks), 200

@app.route("/api/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    data = request.get_json()

    completed = data.get("completed") if data else None

    if not isinstance(completed, bool):
        return jsonify({"error": "Completed status must be a boolean"}), 400  
     
    with get_db_connection() as connection:
        with connection.cursor(row_factory=dict_row) as cursor:
            cursor.execute("UPDATE tasks SET completed = %s WHERE id = %s RETURNING id, title, completed;", (completed, task_id ))
            task = cursor.fetchone()

    if not task:
        return jsonify({"error": "Task not found"}), 404

    return jsonify(task), 200

@app.route("/api/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):

    with get_db_connection() as connection:
        with connection.cursor(row_factory=dict_row) as cursor:
            cursor.execute("DELETE FROM tasks WHERE id = %s RETURNING id, title, completed;", (task_id,))
            task = cursor.fetchone()
            
    if not task:
        return jsonify({"error": "Task not found"}), 404
    
    return jsonify(task), 200
