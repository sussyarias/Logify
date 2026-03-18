from app.database.init_db import create_tables
from app.services.userService import create_user, get_users, update_user, delete_user
from app.services.expenseService import create_expense, get_expenses, get_expense_with_category, update_expense, delete_expense
from app.services.categoryService import create_category, get_categories, update_category, delete_category
from app.services.taskService import create_task, get_tasks, get_user_tasks, delete_specific_task

if __name__ == "__main__":
    create_tables()
