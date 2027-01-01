# # base_test(parent)-->rag(response,report),chatbot(response,report),agent(response,report)
# attributes:test_id(int),test_name(str),test_execution(str(run r not run)),test status(str(pass or fail))

class BaseTest:
    def __init__(self,test_id,test_name,test_execution,test_status):
        self.test_id=test_id
        self.test_name=test_name
        self.test_execution=test_execution
        self.test_status=test_status
class Rag(BaseTest):
    def response(self):
        print("Rag is answering")
    def report(self):
        print(f"test id:{self.test_id} |test_name:{self.test_name}| test execution:{self.test_execution} |test status:{self.test_status}")
class ChatBot(BaseTest):
    def response(self):
        print("Chatbot is answering")
    def report(self):
        print(f"test id:{self.test_id} |test_name:{self.test_name}| test execution:{self.test_execution} |test status:{self.test_status}")
class Agent(BaseTest):
    def response(self):
        print("Agent is answering")
    def report(self):
        print(f"test id:{self.test_id} |test_name:{self.test_name}| test execution:{self.test_execution} |test status:{self.test_status}")
obj1=Rag(1,"gg","run","pass")
obj2=Agent(2,"ss","run","pass")
obj3=ChatBot(3,"dd","run","pass")
obj1.report()
obj1.response()
obj2.report()
obj2.response()
obj3.report()
obj3.response()


    
    
