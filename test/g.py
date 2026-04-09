import os
from groq import Groq

# Put your actual key inside the quotes right here!
# It should look something like: "gsk_abc123xyz..."
client = Groq(API_KEY_HERE)

response = client.chat.completions.create(
    model="llama-3.1-8b-instant", 
    messages=[
        {
            "role": "user",
            "content": "is riotfund.com a legit website? just say me yes or no and give a score for it out of 100, no other information is needed."
        }
    ],
    temperature=0.0, 
    max_tokens=20 
)

print(response.choices[0].message.content)