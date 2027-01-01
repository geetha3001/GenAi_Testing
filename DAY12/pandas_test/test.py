import pandas as pd
data={
    "question":[
        "What is the admission process?",
        "What is the exam fee?",
        "when does college reopen?"
    ],
    "expected_answer":[
        "Submit the admission form.",
        "The exam fee is 1000",
        "college reopens in after pongal 18 jan"
    ],
    "actual_answer":[
        "Submit the admission form",
        "The exam fee is 1500",
        "college reopens in june"
    ],
    "context":
    [
        "Admission requires a complete form",
        "exam fee is 1000",
        "college reopens in june"
    ]
 }

df=pd.DataFrame(data)
# print(df.head())
#  print(df.shape)
#  print(df.info())

df.to_csv("test.csv")
print("saved successfully")

# print(df[['question','context']])

#filter records
print(df[df['context']=="exam fee is 1000"])
