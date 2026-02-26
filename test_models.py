from google import genai

API_KEY = "AIzaSyA8HxOLxG6xJzMBzzRAFS2IfM7pVGVuulQ"
client = genai.Client(api_key=API_KEY)

print("\nAvailable Models:\n")
for m in client.models.list():
    print(m.name)
