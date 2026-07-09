import unittest
from core.intent_classifier import IntentClassifier

class TestIntentClassifier(unittest.TestCase):
    def setUp(self):
        """
        setUp runs before the tests.
        We instantiate our actual ML Intent Classifier.
        (Note: train_model.py must have been run previously so .pkl files exist)
        """
        self.classifier = IntentClassifier()

    def test_intent_prediction_greetings(self):
        """
        Test Case 1: Does it correctly identify a greeting?
        Explanation: We pass 'hello there' and expect the intent to be 'greetings'.
        We also expect the confidence to be relatively high.
        """
        result = self.classifier.predict_intent("hello there")
        
        # We assert that the model correctly guessed 'greetings'
        self.assertEqual(result["intent"], "greetings", "Failed to identify greeting intent.")
        
        # We assert that the confidence score is a positive number
        self.assertGreater(result["confidence"], 0.0, "Confidence should be greater than 0.")

    def test_intent_prediction_programming(self):
        """
        Test Case 2: Does it correctly identify a programming question?
        Explanation: We pass 'how to learn python' and expect 'programming'.
        """
        result = self.classifier.predict_intent("how to learn python")
        self.assertEqual(result["intent"], "programming", "Failed to identify programming intent.")

    def test_low_confidence_fallback(self):
        """
        Test Case 3: Does it fallback to Gemini when confused?
        Explanation: We pass a random string that wasn't in our training data.
        The confidence should be low, meaning 'handled_locally' should be False.
        """
        result = self.classifier.predict_intent("quantum physics string theory relativity")
        
        # If it's a completely unseen topic, it shouldn't be handled locally.
        # The routing engine will see False and forward it to Gemini.
        self.assertFalse(result["handled_locally"], "Complex unseen queries should not be handled locally.")

if __name__ == "__main__":
    unittest.main()
