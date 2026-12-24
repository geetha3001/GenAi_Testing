import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)
PROMPT="""
(Role) Act as a college Admin for a engineering college
 (context) the college admission starts from mid june. the admission is based on the eapcet rank. admission fee costs around 5000. 
(constraint)don't hallucinate answers. 
(format)in json
"""

response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents="PROMPT" 
)

print(response.text)