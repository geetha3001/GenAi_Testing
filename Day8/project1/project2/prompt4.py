import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)
PROMPT="""
(Role): you are an senior QA Engineer in developing e-commerce website.
(context): the user should only get access to his/her account only after validating his credentials. they shoould be able to add items to the cart  and should be visible.
the items in the cart should show the total amount. the checkout page should conform the order with correct rules.
(task)Generate 5 test cases for login ,cart and checkout pages in e-commerce website.
(constraints)don't generate vague test cases,generate 40%negative test cases.
(format)in json
"""

response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents="PROMPT" 
)

print(response.text) 