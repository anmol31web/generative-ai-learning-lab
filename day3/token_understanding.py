import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API Key not found")

client = Groq(api_key=my_api_key)

model = "llama-3.3-70b-versatile"

prompts = [
    "hi",
    "Explain time travel in detail",
    "Write a 1000-word essay on machine learning"
]

for prompt in prompts:

    messages = [
        {
            "role": "user",
            "content": prompt
        }
    ]

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=2,
        max_tokens=50
    )

    usage = response.usage

    print(f"\nPrompt: {prompt}")
    print(f"Prompt Tokens: {usage.prompt_tokens}")
    print(f"Completion Tokens: {usage.completion_tokens}")
    print(f"Total Tokens: {usage.total_tokens}")

    print("\nResponse:")
    print(response.choices[0].message.content)
    print(f"finish Reason: {response.choices[0].finish_reason}")