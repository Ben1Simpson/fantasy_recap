from yahoo_oauth import OAuth2
import requests

# Create OAuth session
oauth = OAuth2(
    consumer_key="dj0yJmk9MEo1YXpNTUYyb0MyJmQ9WVdrOVFsZE9ZM0JSY1hjbWNHbzlNQT09JnM9Y29uc3VtZXJzZWNyZXQmc3Y9MCZ4PTIy",
    consumer_secret="6ad18733dcbe1a3122d08ec171ee6af4e7333b13"
)

# Refresh if needed
if not oauth.token_is_valid():
    oauth.refresh_access_token()

print("Access token:", oauth.access_token)
print("Refresh token:", oauth.refresh_token)

# 🔑 Get the GUID by calling Yahoo's Profile API
response = requests.get(
    "https://fantasysports.yahooapis.com/fantasy/v2/users;use_login=1",
    headers={"Authorization": f"Bearer {oauth.access_token}"}
)

print("Raw response:", response.text)
