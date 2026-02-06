import os
from fastapi import FastAPI, HTTPException
from dotenv import load_dotenv
import google.generativeai as genai

# configure .env
load_dotenv()
generative_configure = {
    "max_output_tokens": 100
}
app = FastAPI()

# config genai
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# model
model = genai.GenerativeModel("gemini-flash-latest", generation_config=generative_configure)

@app.post("/")
async def quote_generater():
    try:
        prompt = "What is AI?"
        response = model.generate_content(prompt=prompt)
        
        # check if response is empty
        if not response or not response.text:
            raise ValueError("You are getting an empty response")
        
        return {"quote": response.text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
