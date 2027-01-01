from dataclasses import dataclass
@dataclass
class TestCase:
    test_id:int
    test_title : str
    expected : str
    actual: str
    status:str
test_cases =[
    TestCase(101,"Verify login","Success","Success","Passed"),
    TestCase(1012,"Verify login buttons","Success","Not working","failed")
]
for test in test_cases:
    print(test)