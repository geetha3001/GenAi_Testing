import json
test_cases ={
    "id":"TC_001",
    "title":"verify login success",
    "preconditions":"Chrome Browser",
    "steps":"open-click-insert-check",
    "expected":"login success"
    }
with open("test.json","w") as f:
    json.dump(test_cases,f,indent="")

print("Data saved!")

#load data from json file
with open("test.json","r") as f:
    loaded_data = json.load(f)
print("ID:", loaded_data["id"])
print("Title:", loaded_data["title"])