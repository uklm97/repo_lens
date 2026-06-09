import os
from loguru import logger
from dotenv import load_dotenv
from google import genai  # Import the new Google GenAI SDK

# Load environment variables from the .env file
load_dotenv()

class OpenRouterClient:  # Keeping the class name identical so main.py doesn't break!
    def __init__(self):
        # The SDK automatically looks for GEMINI_API_KEY inside your .env file
        self.api_key = os.getenv("GEMINI_API_KEY")
        
        if not self.api_key:
            logger.error("GEMINI_API_KEY is missing! Did you add it to your .env file?")
            self.client = None
        else:
            self.client = genai.Client()

    async def generate_global_report(self, repo_summary: list) -> str:
        """Sends collected local summaries to Gemini for a pro-tier architectural critique."""
        if not self.client:
            return "Configuration Error: Gemini API client could not initialize."

        formatted_summary = "\n".join([f"- File: {item['file']}\n  Summary: {item['summary']}" for item in repo_summary])
        
        prompt = (
            "You are an elite principal software architect. Review this high-level map of a code repository "
            "and generate a highly polished markdown report containing:\n"
            "1. Architectural Overview (how these files conceptually relate to each other)\n"
            "2. Potential Design Pattern suggestions or structural bottlenecks\n"
            "3. Security/Scalability areas of focus.\n\n"
            f"Repository Structural Context:\n{formatted_summary}"
        )

        try:
            logger.info("Connecting directly to Google AI Studio infrastructure...")
            # Utilizing Gemini's developer tier for lightning-fast, free macro analysis
            response = self.client.models.generate_content(
                model='gemini-2.5-flash',
                contents=prompt,
            )
            return response.text
        except Exception as e:
            logger.error(f"Google AI Studio invocation failed: {e}")
            return f"Failed to compile report. Error detail: {e}"