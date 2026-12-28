
# 1. Import os module
import os
# 2. Import load_dotenv
from dotenv import load_dotenv
# 3. Import Gemini SDK
from google import genai
# 4. Load environment variables from .env
load_dotenv()
# 5. Initialize Gemini client
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# 6. Create reusable function for sending prompts to Gemini
def get_llm_response(prompt):

    # 7. Send prompt to Gemini
    response = client.models.generate_content(
        model="models/gemini-3.5-flash-lite",
        contents=prompt
    )

    # 8. Return generated text
    return response.text
