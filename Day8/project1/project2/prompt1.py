import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)
PROMPT="""
(Role)You are a senior QA Engineer working for building an e-commerce website project.

(context)when we wanted to edit the existing product details or adding the extra details we will use updation of product details in our website.

(task)write 5 test cases for updating the product details in e-commerce website

(Constraints) write exactly 5 test cases . which should contain 40% negative test cases.check whether the words exceeding 1000 .strictly provide test cases only for updating the produ ct details.

(format)in json

(example)is limit exceeding 1000 words.
"""

response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents="PROMPT" 
)

print(response.text)