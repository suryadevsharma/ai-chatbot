import os
from dotenv import load_dotenv
from google import genai

# Load .env file
load_dotenv()

# Get API key securely
API_KEY = os.getenv("GOOGLE_API_KEY")

# Create client
client = genai.Client(api_key=API_KEY)

print("\nAvailable Models:\n")

for m in client.models.list():
    print(m.name)