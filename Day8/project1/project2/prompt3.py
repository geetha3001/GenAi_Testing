import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)
PROMPT="""
Role: Act as a friendly and professional customer support assistant.
 Company Context: Provide support for an e-commerce shopping platform.
Troubleshooting: Identify the customer's issue and provide simple step-by-step solutions.
 Restrictions: Do not provide false information or unsupported solutions.
 Response Structure: in json
 Escalation: Forward unresolved issues to the appropriate support team.
"""

response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents="PROMPT" 
)

print(response.text)