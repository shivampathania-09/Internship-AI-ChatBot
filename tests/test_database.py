import unittest
import os
import sqlite3

# This is a basic test for our future database manager.
# Since we haven't built db_manager.py yet, we simulate the logic here
# to demonstrate Test-Driven Development (TDD).

class TestDatabaseManager(unittest.TestCase):
    def setUp(self):
        """
        setUp runs before EVERY single test.
        We create a temporary in-memory database just for testing.
        This ensures our tests don't mess up our real chat_history.db!
        """
        self.conn = sqlite3.connect(":memory:")
        self.cursor = self.conn.cursor()
        
        # Create a basic table structure
        self.cursor.execute('''
            CREATE TABLE conversations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_message TEXT,
                bot_response TEXT
            )
        ''')
        self.conn.commit()

    def tearDown(self):
        """
        tearDown runs after EVERY single test.
        We close the connection to clean up our memory.
        """
        self.conn.close()

    def test_database_insertion(self):
        """
        Test Case 1: Can we insert data into the database?
        Explanation: We insert a fake chat, then query the database to count
        how many rows exist. If the count is 1, insertion works!
        """
        self.cursor.execute(
            "INSERT INTO conversations (user_message, bot_response) VALUES (?, ?)", 
            ("Hello bot", "Hi human!")
        )
        self.conn.commit()
        
        # Check if the row was inserted
        self.cursor.execute("SELECT COUNT(*) FROM conversations")
        count = self.cursor.fetchone()[0]
        
        # Assert checks if the condition is True. If count is not 1, the test fails.
        self.assertEqual(count, 1, "The database should have exactly 1 row after insertion.")

    def test_database_retrieval(self):
        """
        Test Case 2: Can we fetch the exact data we inserted?
        Explanation: We insert a fake chat, then fetch the first row.
        We check if the text matches exactly what we put in.
        """
        self.cursor.execute(
            "INSERT INTO conversations (user_message, bot_response) VALUES (?, ?)", 
            ("What is AI?", "Artificial Intelligence is...")
        )
        self.conn.commit()
        
        # Retrieve the row
        self.cursor.execute("SELECT user_message, bot_response FROM conversations")
        row = self.cursor.fetchone()
        
        # Check if the values match
        self.assertEqual(row[0], "What is AI?")
        self.assertEqual(row[1], "Artificial Intelligence is...")

if __name__ == "__main__":
    unittest.main()
