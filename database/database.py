import sqlite3
import os

DATABASE_PATH = os.path.join(
    os.path.dirname(__file__),
    "complaints.db"
)


# Database connection
def get_connection():

    conn = sqlite3.connect(DATABASE_PATH)

    conn.row_factory = sqlite3.Row

    return conn


# Initialize database
def init_db():

    conn = get_connection()

    cursor = conn.cursor()

    schema_path = os.path.join(
        os.path.dirname(__file__),
        "schema.sql"
    )

    with open(schema_path, "r") as file:

        cursor.executescript(file.read())

    conn.commit()

    conn.close()

    print("Database initialized successfully!")
    #code