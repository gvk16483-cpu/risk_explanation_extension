import requests

# 1. Get these for free from your Cloudflare Dashboard
ACCOUNT_ID = "15dc3c62aedd43b86c0ab732bfafea2e"
API_TOKEN = "cfut_a7MSueJ3lzd2xnJlcJMcUcAVeHdQQXfN64vMBxb4fdb13d1b"

# 2. We use the ultra-fast, lightweight 1B model
url = f"https://api.cloudflare.com/client/v4/accounts/{ACCOUNT_ID}/ai/run/@cf/meta/llama-3.2-1b-instruct"

headers = {
    "Authorization": f"Bearer {API_TOKEN}",
    "Content-Type": "application/json"
}

payload = {
    "messages": [
        {
            "role": "user",
            "content": "is vnrvjiet.ac.in a legitimate website? before saying yes or no go to the website scan it briefly vefore saying yes or no"
        }
    ],
    # Keep output short to maximize speed
    "max_tokens": 100, 
    # Zero temperature for direct, predictable answers
    "temperature": 1.0  

}

response = requests.post(url, headers=headers, json=payload)

if response.status_code == 200:
    # Print out just the AI's answer
    print(response.json()["result"]["response"])
else:
    print(f"Error: {response.status_code} - {response.text}")