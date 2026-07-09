# INTERNSHIP PROJECT REPORT

**Title:** AI-Powered Intelligent Chatbot using Machine Learning and Google Gemini  
**Degree:** Bachelor of Computer Applications (BCA)  

---

## 1. Abstract
The rapid evolution of Artificial Intelligence (AI) has significantly altered human-computer interaction, making automated conversational agents an integral component of modern software systems. This project details the development of an "AI-Powered Intelligent Chatbot," a hybrid conversational agent that bridges the gap between traditional rule-based machine learning classifiers and state-of-the-art Large Language Models (LLMs). Developed using a Python-based backend and a Streamlit frontend, the system utilizes a localized Natural Language Processing (NLP) pipeline leveraging `TfidfVectorizer` and `LogisticRegression` to classify routine intents, thereby reducing latency and API overhead. For complex or unseen queries, the architecture employs a failover mechanism to dynamically route prompts to the Google Gemini API. Furthermore, the application incorporates a SQLite relational database for persistent session tracking and a comprehensive analytics dashboard to monitor user engagement metrics.

## 2. Problem Statement
Many contemporary chatbots rely exclusively on cloud-based LLMs for every interaction. While highly capable, this architecture introduces significant latency, incurs unnecessary API costs for trivial queries, and creates an absolute dependency on continuous internet connectivity. Furthermore, organizations often struggle to analyze chatbot interactions effectively due to a lack of integrated data persistence and visualization tools. There is a demonstrable need for a hybrid chatbot architecture that can intelligently route queries based on local confidence scores while persistently logging data for continuous performance analysis.

## 3. Objectives
The primary objectives of this internship project are as follows:
- **Develop a Hybrid Conversational Agent:** Construct a chatbot that utilizes both local machine learning algorithms and a cloud-based LLM.
- **Implement Intent Classification:** Utilize Scikit-Learn to train a local NLP model capable of classifying standard user intents with high confidence.
- **Integrate Advanced Generative AI:** Implement secure communication with the Google Gemini API to handle complex, generative queries.
- **Ensure Data Persistence:** Design a SQLite database schema to securely store session histories, user prompts, and AI responses.
- **Provide Actionable Analytics:** Develop a visual dashboard utilizing Pandas and Matplotlib to analyze chat volume and user intent distributions.
- **Establish Robust Error Handling:** Implement a production-grade logging system and fail-safe mechanisms for API degradation or missing models.

## 4. System Architecture
The application is structured upon a modular, three-tier architecture:
1. **Presentation Layer (Frontend):** Developed utilizing the Streamlit framework, providing an interactive chat interface and a separate analytics dashboard.
2. **Application Layer (Business Logic):** A Python-driven core consisting of two primary engines:
   - *ML Engine:* Evaluates user input using a pre-trained Logistic Regression model. If the confidence threshold ($>0.80$) is met, it resolves the query locally.
   - *AI Engine:* If the ML Engine's confidence is insufficient, the query is securely routed to the Google Gemini API via the `google-generativeai` SDK.
3. **Data Layer:** A localized SQLite database (`chat_history.db`) that asynchronously logs interactions and intent classifications.

## 5. Technology Stack
- **Programming Language:** Python 3.x
- **Frontend Framework:** Streamlit
- **Machine Learning Library:** Scikit-Learn (scikit-learn, joblib)
- **Generative AI:** Google Gemini API (`google-generativeai`)
- **Data Analysis & Visualization:** Pandas, Matplotlib
- **Database Management:** SQLite3
- **Configuration Management:** Python-dotenv, PyYAML

## 6. Machine Learning Methodology
The localized classification module employs a supervised machine learning approach. 
1. **Data Ingestion:** A predefined dataset (`intents.json`) containing text patterns and corresponding intent labels (e.g., greetings, programming, weather) is loaded.
2. **Feature Extraction:** The `TfidfVectorizer` transforms the raw textual data into a numerical matrix based on Term Frequency-Inverse Document Frequency (TF-IDF).
3. **Model Training:** A `LogisticRegression` classifier is trained on the vectorized data. This algorithm was selected for its high inferential speed and efficiency on smaller text corpora.
4. **Serialization:** The trained model and vectorizer are serialized into binary formats (`.pkl` files) using `joblib` for instantaneous retrieval during application runtime.

## 7. Database Design
The system utilizes SQLite for lightweight, serverless relational data storage. The core schema consists of a single, highly optimized table:
**Table:** `conversations`
- `id` (INTEGER, Primary Key, Auto-increment)
- `session_id` (TEXT, Not Null): A unique UUID generated per user session.
- `user_message` (TEXT, Not Null): The raw textual input from the user.
- `bot_response` (TEXT, Not Null): The generated response (from either ML or Gemini).
- `intent` (TEXT): The classified intent category.
- `timestamp` (DATETIME, Default Current Timestamp).

## 8. Implementation Steps
1. **Environment Initialization:** Configured virtual environments and defined dependencies in `requirements.txt`.
2. **Data Pipeline Construction:** Developed `train_model.py` to process `intents.json` and generate serialized ML artifacts.
3. **Core Module Development:** Programmed `intent_classifier.py` for local routing and `ai_engine.py` for Google API integration.
4. **Database Integration:** Implemented `db_manager.py` to handle CRUD operations safely.
5. **UI & Analytics Development:** Engineered `app.py` for the chatbot interface and `analytics_app.py` for visual data representation.
6. **Refactoring & Optimization:** Integrated the built-in `logging` module across all files to capture system telemetry in `logs/chatbot.log`.

## 9. Testing Strategy
A rigorous Test-Driven Development (TDD) approach was adopted utilizing Python's `unittest` framework:
- **Unit Testing:** `test_database.py` validates SQLite insertion and retrieval using a volatile `:memory:` database to prevent data corruption.
- **Integration Testing:** `test_classifier.py` asserts that known phrases yield high-confidence local classifications, while anomalous phrases yield low confidence, triggering the Gemini fallback.
- **Exception Handling Validation:** `test_ai_engine.py` ensures that missing API keys or network failures raise appropriate exceptions rather than causing fatal system crashes.

## 10. Results
The developed system successfully meets all predefined objectives. The hybrid architecture effectively reduces API dependency by intercepting routine administrative queries locally. The Streamlit interface provides a seamless, stateful user experience across sessions. Furthermore, the robust exception handling ensures that API timeouts or missing environment variables are communicated to the user gracefully, maintaining application stability. The analytics dashboard successfully aggregates historical data, providing clear insights into user behavior.

## 11. Future Scope
While the current iteration is fully functional, several enhancements can be pursued in future developments:
- **Advanced NLP Architectures:** Upgrading the local ML classifier from Logistic Regression to a transformer-based architecture (e.g., fine-tuned BERT) for higher contextual understanding.
- **Retrieval-Augmented Generation (RAG):** Integrating vector databases (like ChromaDB or Pinecone) to allow the chatbot to answer questions based strictly on uploaded internal company documents.
- **Cloud Deployment:** Containerizing the application using Docker and deploying it to cloud infrastructure such as AWS EC2 or Google Cloud Run for public accessibility.
- **Authentication:** Implementing multi-user login mechanisms to provide personalized, isolated chat histories.

## 12. Conclusion
The "AI-Powered Intelligent Chatbot" project serves as a comprehensive demonstration of applied software engineering and data science principles. By integrating classical machine learning methodologies with cutting-edge generative AI, the project achieved a highly efficient, scalable, and resilient conversational agent. The strict adherence to production-grade practices—such as centralized configuration, robust logging, unit testing, and relational database management—ensures that the architecture is not merely an academic exercise, but a viable foundation for enterprise software solutions.
