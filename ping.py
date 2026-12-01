import requests

# 1. Paste your Webhook URL here
WEBHOOK_URL = "https://discord.com/api/webhooks/1562498506860535881/JkOx6cqjY70Te0XkF5MjyBPivYzZISSz-JqrNsWCqW9qXHNGe87otNrXDWWajISRSgq_"

# 2. Your message (Role ID is already included)
message = "## 25 Days of Stakemas reminder: https://itsallatstake.com/stakemas <@&1531548558984220672>"

data = {
    "content": message
    "flags": 4
}

response = requests.post(WEBHOOK_URL, json=data)

if response.status_code == 204:
    print("Success: Ping sent!")
else:
    print(f"Failed: {response.status_code}, {response.text}")
