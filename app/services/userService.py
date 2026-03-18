from app.database.connection import get_connection
from datetime import datetime

def create_user(first_name, last_name, email, password, country):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO users (firstName, lastName, email, password, country, creationDate)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (
        first_name,
        last_name,
        email,
        password,
        country,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))
    conn.commit()
    conn.close()

def get_users():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users")
    rows = cursor.fetchall()

    conn.close()

    return rows

def update_user(user_id, first_name, last_name, email, country):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE users
    SET firstName = ?, lastName = ?, email = ?, country = ?
    WHERE userId = ?
    """, (
        first_name,
        last_name,
        email,
        country,
        user_id
    ))
    conn.commit()
    conn.close()

def delete_user(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    DELETE FROM users
    WHERE userId = ?
    """, (
        user_id,
    ))

    if cursor.rowcount == 0:
        print("Usuario no encontrado")
    else:
        print("Usuario eliminado")
        
    conn.commit()
    conn.close()