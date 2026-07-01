#SQL Functions for adding, displaying, modifying and deleting flights

from database import connection, cursor


def get_accounts():
    cursor.execute("SELECT * FROM accounts")
    return cursor.fetchall()

def select_account(accno):
    cursor.execute("SELECT * FROM accounts WHERE accno = %s", (accno,))
    return cursor.fetchone()

def add_account(accno, name, balance, PIN, attempts):
    cursor.execute(
        "INSERT INTO accounts (accno, name, balance, PIN, attempts) VALUES (%s, %s, %s, %s, %s)",
        (accno, name, balance, PIN, attempts)
    )

def remove_flight(accno):
    cursor.execute("DELETE FROM accounts WHERE accno = %s", (accno,))

def update_flight(accno, field, value):
    query = f"UPDATE accounts SET {field} = %s WHERE accno = %s"
    cursor.execute(query, (value, accno))

def update(account):
    updated_account = select_account(account['accno'])
    if updated_account:
        account.update(updated_account)


# TESTING AREA:
#--------------------------------------------

#type a command...

