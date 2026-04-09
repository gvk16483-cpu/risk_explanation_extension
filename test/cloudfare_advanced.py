import requests

ACCOUNT_ID = "15dc3c62aedd43b86c0ab732bfafea2e"
API_TOKEN = "YOUR_NEW_API_TOKEN" # Please generate a new one!
TARGET_URL = "https://vnrvjiet.ac.in"

# --- STEP 1: PYTHON FETCHES THE WEBSITE ---
try:
    # We pretend to be a normal browser so the site doesn't block us
    browser_headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
    site_response = requests.get(TARGET_URL, headers=browser_headers, timeout=5)
    
    # Grab the first 1500 characters of the website's code/text
    site_content = site_response.text[:1500] 
except Exception as e:
    site_content = f"Failed to load website: {e}"

# --- STEP 2: CLOUDFLARE AI EVALUATES THE TEXT ---
url = f"https://api.cloudflare.com/client/v4/accounts/{ACCOUNT_ID}/ai/run/@cf/meta/llama-3.2-1b-instruct"

headers = {
    "Authorization": f"Bearer {API_TOKEN}",
    "Content-Type": "application/json"
}

# Notice how the prompt changed. We hand the AI the text we just downloaded.
payload = {
    "messages": [
        {
            "role": "user",
            "content": f"I scraped the homepage of {TARGET_URL}. Based on this text, does it look like a legitimate website or a scam? Keep it under 2 sentences. Here is the text: {site_content}"
        }
    ],
    "max_tokens": 50, 
    "temperature": 0.0  
}

ai_response = requests.post(url, headers=headers, json=payload)

if ai_response.status_code == 200:
    print(ai_response.json()["result"]["response"])
else:
    print(f"Error: {ai_response.status_code} - {ai_response.text}")