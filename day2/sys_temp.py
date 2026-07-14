import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
load_dotenv()

my_api_key=os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("api error")

client=Groq(api_key=my_api_key)

model="llama-3.3-70b-versatile"
role="user"
content="suggest a name for my food company"
# SYSTEM

message_system1={
    "role": "system",
    "content":"you are a band manager who suggests name for my food company in one word",
}
message={
    "role":role,
    "content":content,
}
messages=[message_system1,message]
response = client.chat.completions.create(
    model=model,
    messages=messages,
    temperature=2
)

print(response.choices[0].message.content)
