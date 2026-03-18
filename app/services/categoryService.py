from app.database.connection import get_connection
from datetime import datetime

def create_category(name):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO categories (name)
    VALUES (?)
    """, (
        (name,)
    ))
    conn.commit()
    conn.close()

def get_categories():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM categories")
    rows = cursor.fetchall()

    conn.close()

    return rows

def update_category(category_id, name):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE categories
    SET name = ?
    WHERE categoryId = ?
    """, (
        name,
        category_id
    ))
    conn.commit()
    conn.close()

def delete_category(category_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    DELETE FROM categories
    WHERE categoryId = ?
    """, (
        category_id,
    ))

    if cursor.rowcount == 0:
        print("Categoría no encontrada")
    else:
        print("Categoría eliminado")
        
    conn.commit()
    conn.close()