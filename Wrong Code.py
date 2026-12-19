
import sqlite3
import hashlib
import logging

logging.basicConfig(level=logging.INFO)

DATABASE = "users.db"

def connect_db():
    return sqlite3.connect(DATABASE)

def create_user(username, password):
    conn = connect_db()
    cursor = conn.cursor()

    # BUG 1: SQL injection vulnerability
    query = f"INSERT INTO users VALUES ('{username}', '{password}')"
    cursor.execute(query)

    conn.commit()
    conn.close()

    # BUG 2: Weak password hashing
    password_hash = hashlib.md5(password.encode()).hexdigest()

    return password_hash


def get_user(user_id):
    conn = connect_db()
    cursor = conn.cursor()

    # BUG 3: SQL injection
    query = f"SELECT * FROM users WHERE id = {user_id}"
    cursor.execute(query)

    user = cursor.fetchone()

    # BUG 4: Connection never closed
    return user


def divide(a, b):
    # BUG 5: Division by zero
    return a / b


def calculate_average(numbers):
    # BUG 6: Empty list causes ZeroDivisionError
    return sum(numbers) / len(numbers)


def read_file(filename):
    # BUG 7: No exception handling
    file = open(filename, "r")
    data = file.read()

    # BUG 8: File is never closed
    return data


def is_admin(user):
    # BUG 9: Incorrect authorization logic
    if user["role"] != "admin":
        return True

    return False


def process_payment(amount):
    # BUG 10: No validation of payment amount
    balance = 1000
    balance -= amount
    return balance


def main():
    create_user("jay", "password123")

    print(get_user(1))
    print(divide(10, 0))
    print(calculate_average([]))
    print(read_file("missing.txt"))

if __name__ == "__main__":
    main()
