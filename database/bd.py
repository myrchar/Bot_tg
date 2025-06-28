import sqlite3
from datetime import datetime
import json

DB_NAME = 'search_history.db'

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS search_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            chat_id INTEGER NOT NULL,
            query TEXT,
            count INTEGER,
            genre TEXT,
            result_text TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    conn.commit()
    conn.close()

def add_search_history(chat_id, query, count, genre, result_text):
    if isinstance(genre, (dict, list)):
        genre_str = json.dumps(genre, ensure_ascii=False)
    elif genre is None:
        genre_str = ''
    else:
        genre_str = genre

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute('''
        INSERT INTO search_history (chat_id, query, count, genre, result_text, timestamp)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (chat_id, query, count, genre_str, result_text, datetime.now()))

    conn.commit()
    conn.close()

def get_user_history(chat_id, limit=5):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute('''
        SELECT query, count, genre, result_text, timestamp
        FROM search_history
        WHERE chat_id = ?
        ORDER BY timestamp DESC
        LIMIT ?
    ''', (chat_id, limit))

    rows = cursor.fetchall()
    conn.close()

    history = []
    for query, count, genre, result_text, timestamp in rows:
        history.append({
            'timestamp': timestamp,
            'query': query,
            'count': count,
            'genre': genre,
            'result_text': result_text
        })
    return history
