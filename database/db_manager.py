import sqlite3
import os
from utils.logger import get_logger

logger = get_logger("DBManager")

class DatabaseManager:
    def __init__(self, db_path="database/chat_history.db"):
        # Ensure the directory exists
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self.db_path = db_path
        self._initialize_db()

    def _get_connection(self):
        """Creates and returns a connection to the SQLite database."""
        return sqlite3.connect(self.db_path)

    def _initialize_db(self):
        """Creates the necessary tables if they don't exist."""
        try:
            with self._get_connection() as conn:
                cursor = conn.cursor()
                # session_id allows us to group messages by conversation
                # intent allows us to run analytics on what users ask
                cursor.execute('''
                    CREATE TABLE IF NOT EXISTS conversations (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        session_id TEXT NOT NULL,
                        user_message TEXT NOT NULL,
                        bot_response TEXT NOT NULL,
                        intent TEXT,
                        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
                    )
                ''')
                conn.commit()
            logger.info("Database initialized successfully.")
        except Exception as e:
            logger.error(f"Failed to initialize database: {e}")

    def insert_chat(self, session_id, user_message, bot_response, intent):
        """Inserts a single chat interaction into the database."""
        try:
            with self._get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute('''
                    INSERT INTO conversations (session_id, user_message, bot_response, intent)
                    VALUES (?, ?, ?, ?)
                ''', (session_id, user_message, bot_response, intent))
                conn.commit()
        except Exception as e:
            logger.error(f"Failed to insert chat: {e}")
            raise e

    def fetch_all_data_for_analytics(self):
        """Fetches all rows for the analytics dashboard."""
        try:
            with self._get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM conversations")
                columns = [description[0] for description in cursor.description]
                rows = cursor.fetchall()
                return columns, rows
        except Exception as e:
            logger.error(f"Failed to fetch analytics data: {e}")
            return [], []
