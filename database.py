import sqlite3
import os

def init_db():
    conn = sqlite3.connect("game_data.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS matches (
        id INTEGER PRIMARY KEY AUTOINCREMENT, 
        game TEXT,
        winner TEXT,
        score TEXT,
        time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()


def save_match(game, winner, score):
    conn = sqlite3.connect("game_data.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO matches (game, winner, score)
    VALUES (?, ?, ?)
    """, (game, winner, score))

    conn.commit()
    conn.close()


def get_matches():
    print("DB path:", os.path.abspath("game_data.db"))
    conn = sqlite3.connect("game_data.db")
    cursor = conn.cursor()

    cursor.execute("SELECT id, game, winner, score , time FROM matches ORDER BY time DESC")
    data = cursor.fetchall()

    conn.close()
    return data

def delete_match(match_id):
    conn = sqlite3.connect("game_data.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM matches WHERE id = ?", (match_id,))
    conn.commit()
    conn.close()