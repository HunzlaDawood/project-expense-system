import mysql.connector
from contextlib import contextmanager
from logging_setup import setup_logger

logger=setup_logger("db_helper")




@contextmanager
def get_db_cursor(commit=False):
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="expense_manager"
    )

    cursor = connection.cursor(dictionary=True)
    yield cursor
    if commit:
        connection.commit()
    print("Closing cursor")
    cursor.close()
    connection.close()




def fetch_expenses_for_date(expense_date):
    logger.info(f"This funcation is called with{expense_date}date" )
    with get_db_cursor() as cursor:
        cursor.execute("SELECT * FROM expenses WHERE expense_date = %s", (expense_date,))
        expenses = cursor.fetchall()
        #for expense in expenses:
         #   print(expense)
        return(expenses)


def insert_expense(expense_date, amount, category, notes):
    logger.info(f"insert_expense  is called  with  {expense_date}  amount{amount} category{category} notes {notes}")
    with get_db_cursor(commit=True) as cursor:
        cursor.execute(
            "INSERT INTO expenses (expense_date, amount, category, notes) VALUES (%s, %s, %s, %s)",
            (expense_date, amount, category, notes)
        )


def delete_expenses_for_date(expense_date):
    logger.info(f"delete expense  with this {expense_date} date")
    with get_db_cursor(commit=True) as cursor:
        cursor.execute("DELETE FROM expenses WHERE expense_date = %s", (expense_date,))

def fetch_expense_summary(start_date,end_date):
    logger.info(f" fetch_expense_summary is  called with start date{start_date} and end date {end_date}")
    with get_db_cursor() as cursor:
        cursor.execute(
            "select category, sum(amount) as total FROM expenses where expense_date between  %s and %s group by category",(start_date,end_date))

        data = cursor.fetchall()
        return data
def fetch_expenses_by_months():
    logger.info(f" fetch_expense_summary is  called for all months")
    with get_db_cursor() as cursor:
        cursor.execute(
            "select month(expense_date) as Month_Number,Monthname(expense_date) as Month_Name,sum(amount) as Total_Amount from expenses group by month(expense_date);"
        )
        data = cursor.fetchall()
        return data
if __name__ == "__main__":
     print(fetch_expense_summary("2024-08-01","2024-08-05"))
