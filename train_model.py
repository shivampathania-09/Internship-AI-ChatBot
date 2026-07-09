import json
import os
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Define paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, 'data', 'intents.json')
MODELS_DIR = os.path.join(BASE_DIR, 'models')

def train():
    print("Starting Model Training Process...")
    
    # Ensure models directory exists
    os.makedirs(MODELS_DIR, exist_ok=True)
    
    # 1. Load Data
    with open(DATA_PATH, 'r') as f:
        data = json.load(f)
        
    X_train = [] # The text patterns
    y_train = [] # The intent labels
    
    # Parse JSON into lists
    for intent_group in data['intents']:
        intent = intent_group['intent']
        for pattern in intent_group['patterns']:
            X_train.append(pattern)
            y_train.append(intent)
            
    print(f"Loaded {len(X_train)} training examples.")

    # 2. Vectorization (Convert text to numbers)
    # TfidfVectorizer converts text to a matrix of TF-IDF features.
    print("Vectorizing text data...")
    vectorizer = TfidfVectorizer(lowercase=True)
    X_train_vectorized = vectorizer.fit_transform(X_train)
    
    # 3. Model Training
    # LogisticRegression is simple, fast, and works well for small text datasets
    print("Training Logistic Regression model...")
    model = LogisticRegression(random_state=42)
    model.fit(X_train_vectorized, y_train)
    
    # 4. Save Artifacts
    # We must save BOTH the model and the vectorizer. 
    # At inference time, user input must be vectorized using the same exact vocabulary.
    vectorizer_path = os.path.join(MODELS_DIR, 'vectorizer.pkl')
    model_path = os.path.join(MODELS_DIR, 'intent_model.pkl')
    
    joblib.dump(vectorizer, vectorizer_path)
    joblib.dump(model, model_path)
    
    print(f"Training Complete! Artifacts saved to '{MODELS_DIR}'")

if __name__ == "__main__":
    train()
