import uuid
from datetime import datetime, timedelta
import random
from database.db_manager import DatabaseManager
import sqlite3
import os

# Connect to database directly to manipulate timestamps for realistic charts
db_path = "database/chat_history.db"
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Clear out the old random testing data
cursor.execute("DELETE FROM conversations")
conn.commit()

# --- 15 Realistic Sample Conversations ---
conversations = [
    # Session 1: Greetings & AI query
    {"user": "Hello there", "bot": "Hello! How can I help you today?", "intent": "greetings", "days_ago": 4},
    {"user": "What exactly are you?", "bot": "I am an intelligent hybrid chatbot powered by a local Machine Learning model and Google's Gemini API.", "intent": "unknown", "days_ago": 4},
    
    # Session 2: Programming
    {"user": "how to learn python", "bot": "Programming is a great skill! I can ask Gemini for a detailed Python study plan if you'd like.", "intent": "programming", "days_ago": 4},
    {"user": "Yes, please explain what a list comprehension is.", "bot": "A list comprehension in Python provides a concise way to create lists. It consists of brackets containing an expression followed by a for clause. For example: `[x**2 for x in range(10)]`", "intent": "unknown", "days_ago": 4},
    
    # Session 3: Internship & Education
    {"user": "how to get an internship", "bot": "Getting an internship is all about building projects and networking. I can ask Gemini for a detailed plan!", "intent": "internship", "days_ago": 3},
    {"user": "what is computer science", "bot": "Education is the key to success. Feel free to ask a specific question, and I'll consult my deeper AI knowledge.", "intent": "education", "days_ago": 3},
    
    # Session 4: Jokes & Weather
    {"user": "tell me a joke", "bot": "Why do programmers prefer dark mode? Because light attracts bugs!", "intent": "jokes", "days_ago": 3},
    {"user": "what is the weather", "bot": "I am currently not connected to a live weather API, but I hope it's sunny wherever you are!", "intent": "weather", "days_ago": 3},
    
    # Session 5: Programming deep dive
    {"user": "What is machine learning?", "bot": "Machine learning is a subset of AI where systems learn from data to identify patterns and make decisions with minimal human intervention.", "intent": "programming", "days_ago": 2},
    {"user": "What is the difference between supervised and unsupervised learning?", "bot": "Supervised learning uses labeled data to train models (like predicting house prices). Unsupervised learning looks for hidden patterns in unlabeled data (like grouping customers).", "intent": "unknown", "days_ago": 2},
    
    # Session 6: Greetings & Goodbye
    {"user": "hi bot", "bot": "Hello! How can I help you today?", "intent": "greetings", "days_ago": 2},
    {"user": "bye bot", "bot": "Goodbye! Have a great day ahead!", "intent": "goodbye", "days_ago": 2},
    
    # Session 7: General AI
    {"user": "Can you solve a math problem?", "bot": "Yes! Google Gemini can handle complex mathematical reasoning. What is your problem?", "intent": "unknown", "days_ago": 1},
    {"user": "What is 15 * 24?", "bot": "15 multiplied by 24 is 360.", "intent": "unknown", "days_ago": 1},
    
    # Session 8: Internship Tips
    {"user": "resume for internship", "bot": "Getting an internship is all about building projects. Let me know if you want Gemini to write a resume template for you.", "intent": "internship", "days_ago": 0},
]

print("Injecting highly realistic QA data into SQLite...")

session_tracker = {}

for msg in conversations:
    days_ago = msg["days_ago"]
    # Group by days_ago to simulate sessions
    if days_ago not in session_tracker:
        session_tracker[days_ago] = str(uuid.uuid4())
        
    session_id = session_tracker[days_ago]
    
    # Generate timestamp
    base_time = datetime.now() - timedelta(days=days_ago)
    # Add random minutes so they don't all look like they happened at the exact same second
    simulated_time = base_time + timedelta(minutes=random.randint(1, 45))
    timestamp_str = simulated_time.strftime('%Y-%m-%d %H:%M:%S')
    
    cursor.execute('''
        INSERT INTO conversations (session_id, user_message, bot_response, intent, timestamp)
        VALUES (?, ?, ?, ?, ?)
    ''', (session_id, msg["user"], msg["bot"], msg["intent"], timestamp_str))

conn.commit()
conn.close()
print("Successfully generated professional analytics data!")
