from cerebras.cloud.sdk import Cerebras

# Pass the string directly! Do NOT use os.environ.get() here.
client = Cerebras(
    api_key="csk-9e9mj42yttnn6hptj9hd8yec4cn8rnrd3dffkkw8vecxck9p" 
)

chat_completion = client.chat.completions.create(
    messages=[
        {
            "role": "user",
            "content": "is vnrvjiet.ac.in a legitimate website? before saying yes or no go to the website scan it briefly and then give me a score for it out of 100,. also give a simple explanation why you gave that score"
        }
    ],
    # gpt-oss-120b is a great model, but if you want the absolute fastest 
    # sub-second speed for your URL check later, change this to "llama3.1-8b"
    model="llama3.1-8b",
)

print(chat_completion.choices[0].message.content)