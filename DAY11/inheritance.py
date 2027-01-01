class Parent:
    def hellop(self):
        print("Hello Parent")
class Child(Parent):
    def helloC(self):
        print("Hello Child")
child=Child()
child.hellop()
child.helloC()