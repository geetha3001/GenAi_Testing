class Tester:
    def __init__(self,tester_name,tester_id):
        self.tester_name=tester_name,
        self.tester_id=tester_id
    def login(self):
        print(f"Tester {self.tester_name} (ID: {self.tester_id}) is logged in")
    def run(self):
        print("tester is running test cases")
class ManualTester(Tester):
    def execute_manual_test(self):
        print("Manual tester is working")
    def run(self):
            print("Manual_tester is running test cases")
class AutomationTester(Tester):
    def execute_automation_test(self):
        print("Automation tester is working")
manual=ManualTester("SOMESWARI",101)
manual1=AutomationTester("SOMESWARI",101)
manual1.login()
manual.execute_manual_test()
manual1.login()
manual1.execute_automation_test()
manual.run()