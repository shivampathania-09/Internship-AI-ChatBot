import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from database.db_manager import DatabaseManager
from utils.logger import get_logger

logger = get_logger("AnalyticsApp")

def load_data():
    """Loads data from SQLite and converts it into a Pandas DataFrame."""
    db = DatabaseManager()
    columns, rows = db.fetch_all_data_for_analytics()
    if not rows:
        return pd.DataFrame() # Empty dataframe
    
    df = pd.DataFrame(rows, columns=columns)
    # Convert string timestamp to proper datetime objects
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    # Extract just the date for daily counts
    df['date'] = df['timestamp'].dt.date
    return df

def run_analytics():
    st.set_page_config(page_title="Chatbot Analytics", layout="wide")
    st.title("📊 Chatbot Analytics Dashboard")
    st.markdown("Monitor your AI Chatbot's performance and usage here.")

    df = load_data()

    if df.empty:
        st.warning("No data found in the database. Go chat with the bot first!")
        return

    # --- 1. KEY METRICS (Top Row) ---
    col1, col2, col3 = st.columns(3)
    
    total_messages = len(df)
    total_sessions = df['session_id'].nunique()
    avg_msg_per_session = total_messages / total_sessions if total_sessions > 0 else 0

    col1.metric("Total Messages", total_messages)
    col2.metric("Total Conversations (Sessions)", total_sessions)
    col3.metric("Avg Messages / Session", f"{avg_msg_per_session:.1f}")

    st.divider()

    # --- 2. CHARTS (Bottom Row) ---
    col_chart1, col_chart2 = st.columns(2)

    with col_chart1:
        st.subheader("Top User Intents")
        # Count how many times each intent appeared
        intent_counts = df['intent'].value_counts()
        
        # Plot using Matplotlib
        fig, ax = plt.subplots()
        intent_counts.plot(kind='bar', ax=ax, color='skyblue', edgecolor='black')
        ax.set_ylabel("Count")
        ax.set_xlabel("Intent Category")
        # Rotate x labels for better readability
        plt.xticks(rotation=45)
        st.pyplot(fig)
        
    with col_chart2:
        st.subheader("Daily Chat Volume")
        # Count messages per day
        daily_counts = df.groupby('date').size()
        
        fig2, ax2 = plt.subplots()
        daily_counts.plot(kind='line', ax=ax2, marker='o', color='coral', linewidth=2)
        ax2.set_ylabel("Messages Sent")
        ax2.set_xlabel("Date")
        st.pyplot(fig2)

if __name__ == "__main__":
    run_analytics()
