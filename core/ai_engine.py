import os
import google.generativeai as genai
from google.api_core.exceptions import GoogleAPIError, RetryError
from utils.logger import get_logger

logger = get_logger("AIEngine")

class AIEngine:
    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY")
        self.is_configured = False
        
        if not self.api_key:
            logger.error("GEMINI_API_KEY is missing from environment variables.")
        else:
            try:
                genai.configure(api_key=self.api_key)
                # Using gemini-3.5-flash which is the standard text model available
                self.model = genai.GenerativeModel('gemini-3.5-flash')
                self.is_configured = True
                logger.info("Gemini API configured successfully.")
            except Exception as e:
                logger.error(f"Failed to configure Gemini API: {e}")

    def generate_response(self, prompt: str) -> str:
        """
        Sends a prompt to Gemini and returns the response.
        Handles API keys, connectivity, and API errors gracefully.
        """
        if not self.is_configured:
            logger.error("Attempted to generate response but API is not configured.")
            return "Error: AI Engine is not configured. Please check your API keys."
            
        try:
            # Setting a timeout helps prevent the app from hanging indefinitely on bad internet
            response = self.model.generate_content(prompt)
            if response and response.text:
                return response.text
            else:
                logger.warning("Gemini API returned an empty response.")
                return "I'm sorry, I couldn't generate a response to that."
                
        except RetryError as e:
            logger.error(f"Network/Connectivity Error: {e}")
            return "Error: I'm having trouble connecting to the internet. Please try again later."
        except GoogleAPIError as e:
            logger.error(f"Gemini API Error: {e}")
            return "Error: The AI service is currently experiencing issues. Please check your API key and connection."
        except Exception as e:
            logger.error(f"Unexpected Error in AI Engine: {e}")
            return "An unexpected error occurred while processing your request."
