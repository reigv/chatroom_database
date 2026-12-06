import sqlite3
from datetime import datetime

DB_NAME = 'chat.db'

def get_connection():
    return sqlite3.connect(DB_NAME)

def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute('''

        CREATE TABLE IF NOT EXISTS users (
            user_id         INTEGER PRIMARY KEY,
            username        TEXT UNIQUE NOT NULL,
            password_hash   TEXT NOT NULL 
                                                    )

''')

    cursor.execute('''
    
    CREATE TABLE IF NOT EXISTS messages (
            message_id INTEGER PRIMARY KEY,
            sender     TEXT NOT NULL,
            content    TEXT NOT NULL,
            sent_at    TEXT NOT NULL
                                            )

    ''')

    conn.commit()
    conn.close()


def simple_hash(password):
    total =0
    for char in password:
        total += ord(char)
# add up letter code ,, order not matter
    return total

def create_account(username, password):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute('INSERT INTO users (username, password_hash) VALUES (?, ?)', (username, simple_hash(password)))
        conn.commit()

        return True
    
    except sqlite3.IntegrityError as e:  # catch username already taken
        return False

    finally: conn.close()

def login(username, password):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute('SELECT password_hash FROM users WHERE username = ?', (username, ))  # comma to make it a tuple
    row = cursor.fetchone()  #only one row needed
    conn.close()

    if row is None:
        return False

    return row[0] == str(simple_hash(password))


# if __name__ == '__main__':
#     create_tables()

#     print(create_account('son', '1234'))
#     print(create_account('son', 'abcd'))
#     print(create_account('mike', '4321'))

#     print(login('son', '1234'))
#     print(login('son', 'abcd'))
#     print(login('nobody', '1234'))

# >>> ===NEW FEATURES=== <<<
def save_messages(sender, content):
    conn = get_connection()
    cursor = conn.cursor()

    sent_at = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    cursor.execute('INSERT INTO messages (sender, content, sent_at) VALUES (?,?,?)', (sender, content, sent_at))

    conn.commit()
    conn.close()


