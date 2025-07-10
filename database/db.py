import sqlite3


def init_db():
    with sqlite3.connect('bot_database.db') as conn:
        cursor = conn.cursor()
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            request TEXT,
            date_request TEXT
        )
        ''')
        conn.commit()

def add_request(user_id, request, date_request):
    with sqlite3.connect('bot_database.db') as conn:
        cursor = conn.cursor()
        cursor.execute('''
        INSERT INTO history (user_id, request, date_request) VALUES (?, ?, ?)
        ''', (user_id, request, date_request))
        conn.commit()

def get_history(user_id):
    with sqlite3.connect('bot_database.db') as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT date_request, request FROM history WHERE user_id = ? ORDER BY date_request DESC',
                       (user_id,))
        rows = cursor.fetchall()
    return rows

# Инициализация базы (один раз при старте)
init_db()