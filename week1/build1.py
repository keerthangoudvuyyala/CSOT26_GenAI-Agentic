import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ["OPENAI_API_KEY"],
)
def call_model(prompt: str) -> str:
    response = client.chat.completions.create(
        model="openrouter/free",
        messages =[{"role": "user", "content": prompt}]   )
    print(response)

    return response.choices[0].message.content
if __name__ == "__main__":
    print(call_model("What is the capital of Australia?"))