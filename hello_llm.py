import os
from dotenv import load_dotenv
load_dotenv()
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["LLM_API_KEY"],
    base_url=os.environ["LLM_BASE_URL"]
)

response = client.chat.completions.create(
    model=os.environ["LLM_MODEL"],
    messages=[
        {   "role": "system",
            "content": "You are a helpful assistant."
        },
        {
            "role": "user",
            "content": "Explain to me how AI works"
        }
    ]
)
print(response.choices[0].message.content)
print(response.usage.prompt_tokens, "tokens in /",
      response.usage.completion_tokens, "tokens out")
print("finish:", response.choices[0].finish_reason)