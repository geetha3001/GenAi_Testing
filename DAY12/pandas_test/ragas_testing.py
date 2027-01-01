import os
import asyncio
from ragas.metrics.collections import Faithfulness
from dotenv import load_dotenv
from google import genai
from ragas.llms import llm_factory
from ragas.embeddings import GoogleEmbeddings
from datasets import Dataset

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# LLM as a judge
evaluator_llm = llm_factory(
    model=os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite"),
    provider="google",
    client=client,
    temperature=0
)

# Gemini evaluator embeddings
evaluator_embeddings = GoogleEmbeddings(
    client=client,
    model="gemini-embedding-001"
)

# Select metrics to evaluate
faithfulness = Faithfulness(llm=evaluator_llm)

async def evaluate_row(row):
    question = row["question"]
    answer = row["answer"]
    contexts = row["contexts"]

    f_score = await faithfulness.ascore(
        user_input=question,
        response=answer,
        retrieved_contexts=contexts,
    )

    return {
        "question": question,
        "answer": answer,
        "faithfulness": f_score.value,
    }

async def main():
    data = {
        "question": [
            "What is the minimum attendance?",
            "When does the academic session start?"
        ],
        "answer": [
            "Students need 80% attendance.",
            "The academic session starts on 1 July."
        ],
        "contexts": [
            ["Students must maintain 75% attendance."],
            ["The academic session starts on 1 July 2026."]
        ],
        "ground_truth": [
            "Students must maintain 75% attendance.",
            "The academic session starts on 1 July 2026."
        ]
    }

    dataset = Dataset.from_dict(data)

    # Run all rows concurrently
    results = await asyncio.gather(*(evaluate_row(row) for row in dataset))
    print(results)
    print("\nEvaluation completed!")

if __name__ == "__main__":
    asyncio.run(main())