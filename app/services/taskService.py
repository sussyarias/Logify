from app.database.connection import get_connection
from datetime import datetime

def create_task(user_id, title, description):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO tasks (userId, title, description, creationDate)
    VALUES (?, ?, ?, ?)
    """, (
        user_id,
         title,
         description,
         datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))
    conn.commit()
    conn.close()

def get_tasks():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks")
    tasks = cursor.fetchall()

    conn.close()

    if cursor.rowcount == 0:
        print("No hay tareas registradas.")
    else:
        print("Estas son las tareas registradas:")
        for task in tasks:
            print(dict(task))
    
    return tasks

def get_user_tasks(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT * FROM tasks
    WHERE userId = ?
    """, (user_id,))

    tasks = cursor.fetchall()
    conn.close()

    if cursor.rowcount ==0 :
        print("El usuario no tiene tareas pendientes.")
    else:
        print("Estas son sus tareas pendientes:")
        for task in tasks:
            print(dict(task))
    
    return tasks

def delete_specific_task(task_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    DELETE FROM tasks    
    WHERE taskId = ?
    """, (task_id,))

    conn.commit()
    conn.close()