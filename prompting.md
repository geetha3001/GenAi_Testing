# e-commerce website
(Role)You are a senior QA Engineer working for building an e-commerce website project.

(context)when we wanted to edit the existing product details or adding the extra details we will use updation of product details in our website.

(task)write 5 test cases for updating the product details in e-commerce website

(Constraints) write exactly 5 test cases . which should contain 40% negative test cases.check whether the words exceeding 1000 .strictly provide test cases only for updating the produ ct details.

(format)provide this in a markdown table with columns TestID|Scenario|Title|preconditions|steps|test data|Expected result|Actual result

(example)is limit exceeding 1000 words.




# re-writing weak prompt
01-college admission chatbot
Weak prompt- Tell me about admission 

Task:
-define roles
-provide college related information
-define the suitable output format.
 
 Prompt-
 (Role) Act as a college Admin for a engineering college
 (context) the college admission starts from mid june. the admission is based on the eapcet rank. admission fee costs around 5000. 
(constraint)don't hallucinate answers. 
(format)bullet points with suitable one line explanation.
=02- Customer Support Assistance
b                   
weak prompt - help the customer with their problem
Task:
-define customer support role.
-specify the company's product or service context. 
-define how to troubleshoot customer problemss.
-restrict unsupported solutions.
-define response structure and escalation rules.

Prompt-
 Role: Act as a friendly and professional customer support assistant.
 Company Context: Provide support for an e-commerce shopping platform.
Troubleshooting: Identify the customer's issue and provide simple step-by-step solutions.
 Restrictions: Do not provide false information or unsupported solutions.
 Response Structure: Give a greeting, identify the problem, suggest a solution, and close politely.
 Escalation: Forward unresolved issues to the appropriate support team.






#PROMPT FOR GENERATING TESTCASES FOR LOGIN AND CHECKOUT AND CART PAGES
Requirements:

1.1only authorized user should be login with the correct password.
1.2 forget password should work properly

2.1 the desired items should be added to cart by cart button.
2.2 the cart items total amount should be correct and items should be visible.

3.1 the page should redirect to payment page when we click checkout button.
3.2 the paynow button should redirect to payment method.

(Role): you are an senior QA Engineer in developing e-commerce website.
(context): the user should only get access to his/her account only after validating his credentials. they shoould be able to add items to the cart  and should be visible.
the items in the cart should show the total amount. the checkout page should conform the order with correct rules.
(task)Generate 5 test cases for login ,cart and checkout pages in e-commerce website.
(constraints)don't generate vague test cases,generate 40%negative test cases.
(format)table with columns TestID|Scenario|Title|preconditions|steps|test data|Expected result
# response  

| TestID | Scenario | Title | Preconditions | Steps | Test Data | Expected Result |
|---|---|---|---|---|---|---|
| TC_01 | Login | Verify login with valid credentials | User must have a registered account | 1. Open login page. 2. Enter valid username and password. 3. Click Login. | Valid username and password | User should successfully log in and access their account. |
| TC_02 | Login | Verify login with incorrect password | User must have a registered account | 1. Open login page. 2. Enter registered username. 3. Enter incorrect password. 4. Click Login. | Valid username and incorrect password | Login should fail and user should not get access to the account. |
| TC_03 | Forgot Password | Verify forgot password functionality | User must have a registered account | 1. Open login page. 2. Click Forgot Password. 3. Enter registered email. 4. Submit the request. | Registered email address | Password recovery process should work successfully. |
| TC_04 | Cart | Verify adding desired items to cart | User should be logged in and products should be available | 1. Open product page. 2. Select a desired item. 3. Click Add to Cart. 4. Open cart. | Product A - ₹500, Quantity - 2 | Selected item should be visible in the cart and total amount should be ₹1,000. |
| TC_05 | Checkout | Verify checkout and Pay Now navigation | User should be logged in and cart should contain items | 1. Open cart. 2. Click Checkout. 3. Verify payment page. 4. Click Pay Now. | Cart total - ₹1,000 | User should be redirected to the payment page after clicking Checkout and to the payment method after clicking Pay Now. |
