import unittest

# Since we haven't built ai_engine.py yet, we simulate a mock function
# that throws an exception when the API key is missing or invalid.

def mock_gemini_api_call(api_key):
    """
    A mock function pretending to be the Gemini API.
    If the API key is empty, it raises an Exception.
    """
    if not api_key:
        raise ValueError("API Key is missing or invalid!")
    return "This is a response from Gemini."

class TestAIEngine(unittest.TestCase):

    def test_api_exception_handling(self):
        """
        Test Case 1: Does the system safely handle missing API keys?
        Explanation: When deploying to production, sometimes environment variables
        fail to load. We want to ensure our code raises the correct error
        so the chatbot doesn't crash silently.
        """
        
        # We use a context manager (assertRaises) to say:
        # "I expect the following code to trigger a ValueError. 
        # If it DOES trigger it, the test passes!"
        with self.assertRaises(ValueError):
            # We call the function with an empty string (simulating missing key)
            mock_gemini_api_call("")

    def test_api_success_response(self):
        """
        Test Case 2: Does the API return text when successful?
        """
        # Call with a fake but non-empty key
        response = mock_gemini_api_call("FAKE_API_KEY_123")
        
        # Assert the response is a string
        self.assertIsInstance(response, str, "API should return a string text.")

if __name__ == "__main__":
    unittest.main()
