from app.database.connection import get_connection
from datetime import datetime

def create_expense(user_id, category_id, amount, description, date):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO expenses (userId, categoryId, amount, description, date, creationDate)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (
        user_id,
        category_id,
        amount,
        description,
        date,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))
    conn.commit()
    conn.close()

def get_expenses():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()

    conn.close()
    return rows

def get_expense_with_category():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT 
        e.expenseId,
        e.amount,
        e.description,
        e.date,
        c.name as category
    FROM expenses e
    JOIN categories c ON e.categoryId = c.categoryId
    """)

    rows = cursor.fetchall()
    conn.close()

    return rows

def update_expense(expense_id, category_id, amount, description, date):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE expenses
    SET categoryId = ?, amount = ?, description = ?, date = ?
    WHERE expenseId = ?
    """, (
        category_id,
        amount,
        description,
        date,
        expense_id
    ))
    conn.commit()
    conn.close()

def delete_expense(expense_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    DELETE FROM expenses
    WHERE expenseId = ?
    """, (
        expense_id
    ))

    if cursor.rowcount == 0:
        print("Expense no encontrada")
    else:
        print("Expense eliminado")

    conn.commit()
    conn.close()