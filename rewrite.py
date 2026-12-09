import os
from dotenv import load_dotenv
from openai import OpenAI

PRICES = {"gemini-4-hydrogen": (1.50, 7.50), "gemini-3.5-flash-lite": (0.30, 2.50)}

load_dotenv()
client = OpenAI(api_key=os.environ["LLM_API_KEY"],
                base_url=os.environ["LLM_BASE_URL"])
model = os.environ["LLM_MODEL"]

sentence = input("Sentence to make friendlier: ").strip()

response = client.chat.completions.create(
    model=model,
    messages=[{"role": "user", "content":
               f"Rewrite this sentence so it sounds warm and friendly. "
               f"Reply with the sentence only.\n\n{sentence}"}],
)

usage = response.usage
price_in, price_out = PRICES.get(model, (0.0, 0.0))
cost = (usage.prompt_tokens * price_in + usage.completion_tokens * price_out) / 1_000_000

print(response.choices[0].message.content)
print(f"[{usage.prompt_tokens} in - {usage.completion_tokens} out - ${cost:.6f}]")