from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from dotenv import load_dotenv
import os
from google import genai   # pip install google-genai

# ----------------------------------------------------
# 1. CONFIGURE GEMINI API KEY
# ----------------------------------------------------
# Load .env file
load_dotenv()

# Get API key safely from environment
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# Create client
client = genai.Client(api_key=GOOGLE_API_KEY)

# ----------------------------------------------------
# 2. FASTAPI APP + CORS
# ----------------------------------------------------
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ----------------------------------------------------
# 3. STATIC + TEMPLATES
# ----------------------------------------------------
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

# ----------------------------------------------------
# 4. HOME PAGE ROUTE
# ----------------------------------------------------
@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

# ----------------------------------------------------
# 5. ROUTE: CHATBOT RESPONSE
# ----------------------------------------------------
@app.post("/ask")
async def ask(request: Request):
    data = await request.json()
    user_input = data.get("user_input", "")

    if not user_input:
        return {"answer": "Please type something 😌"}

    try:
        # CORRECT MODEL (NO EXTRA COMMA)
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=user_input
        )

        return {"answer": response.text}

    except Exception as e:
        return {"answer": f"Error: {str(e)}"}

import uvicorn

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000)