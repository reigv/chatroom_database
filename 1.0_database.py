import sqlite3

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


if __name__ == '__main__':
    create_tables()
    print('tables created')
