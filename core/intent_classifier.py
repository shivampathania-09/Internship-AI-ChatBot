import os
import json
import joblib
from utils.logger import get_logger

logger = get_logger("IntentClassifier")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODELS_DIR = os.path.join(BASE_DIR, 'models')
DATA_PATH = os.path.join(BASE_DIR, 'data', 'intents.json')

class IntentClassifier:
    def __init__(self):
        # Load the trained model and vectorizer
        self.vectorizer_path = os.path.join(MODELS_DIR, 'vectorizer.pkl')
        self.model_path = os.path.join(MODELS_DIR, 'intent_model.pkl')
        
        try:
            self.vectorizer = joblib.load(self.vectorizer_path)
            self.model = joblib.load(self.model_path)
            logger.info("Successfully loaded ML models from disk.")
        except FileNotFoundError:
            logger.error("Model files not found! Please run train_model.py first.")
            raise Exception("Model files not found! Please run train_model.py first.")
            
        # Load intents JSON to fetch predefined responses
        with open(DATA_PATH, 'r') as f:
            data = json.load(f)
            # Create a dictionary mapping intent to its response for quick lookup O(1)
            self.intent_responses = {item['intent']: item['response'] for item in data['intents']}
            
    def predict_intent(self, text):
        """
        Takes user text, predicts the intent, and returns a dict with intent,
        confidence, and a predefined response (if confidence is high enough).
        """
        # Step 1: Vectorize input
        X_test = self.vectorizer.transform([text])
        
        # Step 2: Predict probabilities
        probabilities = self.model.predict_proba(X_test)[0]
        
        # Find the highest probability and its corresponding class (intent)
        max_prob_index = probabilities.argmax()
        confidence = probabilities[max_prob_index]
        predicted_intent = self.model.classes_[max_prob_index]
        
        result = {
            "intent": predicted_intent,
            "confidence": confidence,
            "handled_locally": False,
            "response": None
        }
        
        # Step 3: Decision Logic
        if confidence > 0.80:
            result["handled_locally"] = True
            result["response"] = self.intent_responses.get(predicted_intent, "I understand.")
            logger.info(f"Local prediction handled: Intent='{predicted_intent}', Confidence={confidence:.2f}")
        else:
            logger.info(f"Confidence too low ({confidence:.2f}). Forwarding to Gemini API.")
            
        return result

# Example usage (for testing):
if __name__ == "__main__":
    classifier = IntentClassifier()
    query = "tell me a joke"
    res = classifier.predict_intent(query)
    print(f"Query: '{query}' -> Prediction: {res}")
