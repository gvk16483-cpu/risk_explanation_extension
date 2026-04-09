from google import genai

client = genai.Client(api_key="AIzaSyDb0QOfGLfccEK6i7Qb-SuIgFeM1MWFiKc")

response = client.models.generate_content(
    model="gemini-3.1-flash-lite-preview",
    contents="is riotfund.com a legit website? just say me yes or no and give a score for it out of 100, no other information is needed. ",
)

print(response.text)