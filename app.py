import streamlit as st
import uuid
from core.intent_classifier import IntentClassifier
from core.ai_engine import AIEngine
from database.db_manager import DatabaseManager
from utils.logger import get_logger

logger = get_logger("StreamlitApp")

# --- App Initialization ---
st.set_page_config(page_title="Intelligent Chatbot", page_icon="🤖")

@st.cache_resource
def load_components():
    """Load heavier components once and cache them in Streamlit."""
    try:
        classifier = IntentClassifier()
    except Exception as e:
        logger.error(f"Failed to load classifier: {e}")
        classifier = None # Fallback

    engine = AIEngine()
    db = DatabaseManager()
    return classifier, engine, db

classifier, engine, db = load_components()

# --- Session State Management ---
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())
    logger.info(f"New user session started: {st.session_state.session_id}")

if "messages" not in st.session_state:
    st.session_state.messages = []

# --- Main UI ---
with st.sidebar:
    st.header("⚙️ Settings")
    if st.button("🗑️ Clear Chat History"):
        st.session_state.messages = []
        st.rerun()

st.title("🤖 Intelligent Chatbot")
st.markdown("Ask me a question! I handle simple queries locally using ML, and complex queries via Google Gemini.")

# Check for major system errors to display user-friendly warnings
if not engine.is_configured:
    st.warning("⚠️ **System Warning:** The Gemini API Key is missing. Complex questions will not work. Please check your `.env` file.")
if not classifier:
    st.warning("⚠️ **System Warning:** Local ML models missing. All queries will be forwarded to Gemini.")

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# --- Chat Logic ---
prompt = st.chat_input("Type your message here...")

if prompt is not None:
    # 1. Handle Empty Input
    prompt = prompt.strip()
    if not prompt:
        st.error("Please enter a valid message.")
        logger.warning("User submitted an empty string.")
    else:
        # Display user message
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # 2. Process Intent Locally OR Forward to API
        bot_response = ""
        predicted_intent = "unknown"

        with st.spinner("Thinking..."):
            try:
                if classifier:
                    result = classifier.predict_intent(prompt)
                    predicted_intent = result["intent"]
                    
                    if result["handled_locally"]:
                        bot_response = result["response"]
                        logger.info("Message handled by local ML Model.")
                    else:
                        bot_response = engine.generate_response(prompt)
                        logger.info("Message handled by Gemini API.")
                else:
                    # ML is down, strictly use Gemini
                    bot_response = engine.generate_response(prompt)
                    logger.info("Message handled by Gemini API (ML Model Offline).")
            except Exception as e:
                bot_response = "I encountered a critical error while thinking. Please try again."
                logger.critical(f"Critical failure during response generation: {e}")

        # Display bot response
        st.session_state.messages.append({"role": "assistant", "content": bot_response})
        with st.chat_message("assistant"):
            st.markdown(bot_response)

        # 3. Save to Database
        try:
            db.insert_chat(st.session_state.session_id, prompt, bot_response, predicted_intent)
        except Exception as e:
            st.toast("⚠️ Failed to save chat to history.", icon="🚨")
            logger.error(f"Database insertion failed from UI: {e}")
