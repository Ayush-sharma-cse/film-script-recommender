
import sqlite3

DB_NAME = "filmforge.db"


def connect():
    return sqlite3.connect(DB_NAME)


def initialize_database():

    conn = connect()

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS movies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            idea TEXT,
            genre TEXT,
            language TEXT,
            story TEXT,
            screenplay TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_movie(title, idea, genre, language,
               story, screenplay):

    conn = connect()

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO movies
        (title, idea, genre, language, story, screenplay)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        title, idea, genre, language,
        story, screenplay
    ))

    conn.commit()
    conn.close()


def get_movies():

    conn = connect()

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM movies ORDER BY id DESC")

    movies = cursor.fetchall()

    conn.close()

    return movies
