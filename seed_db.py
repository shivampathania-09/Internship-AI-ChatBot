import uuid
from datetime import datetime, timedelta
import random
from database.db_manager import DatabaseManager

# This script populates the database with some fake chat history 
# so you can see the analytics dashboard in action!

db = DatabaseManager()

# Fake intents and conversations
intents_pool = ["greetings", "goodbye", "jokes", "programming", "education", "internship", "unknown"]

print("Seeding database with 50 fake messages...")
for i in range(50):
    # Create 5 unique "sessions"
    session_id = f"session_00{random.randint(1, 5)}"
    
    intent = random.choice(intents_pool)
    user_msg = f"User said something about {intent}"
    bot_res = f"Bot replied to {intent}"
    
    db.insert_chat(session_id, user_msg, bot_res, intent)
    
print("Database seeded! Run 'streamlit run analytics_app.py' to view the dashboard.")
