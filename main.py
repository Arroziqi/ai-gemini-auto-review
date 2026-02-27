import os
import json
import base64
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

app = FastAPI()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-3-flash-preview")

if not GEMINI_API_KEY:
    raise RuntimeError("GEMINI_API_KEY not found in .env")

client = genai.Client(api_key=GEMINI_API_KEY)


class AnalyzeRequest(BaseModel):
    imageBase64: str


@app.post("/analyze")
def analyze(request: AnalyzeRequest):
    try:
        # Decode base64
        image_bytes = base64.b64decode(request.imageBase64)

        prompt = """
You are a product review assistant.

Analyze the image, the condition of the product and provide a product review.

answer with bahasa indonesia.

Return ONLY valid JSON in this format:
{
  "rating": integer (1-5),
  "review": string (1-3 sentences)
}
"""

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=[
                prompt,
                types.Part.from_bytes(
                    data=image_bytes,
                    mime_type="image/jpeg"
                ),
            ],
            config=types.GenerateContentConfig(
                temperature=0.4,
                response_mime_type="application/json"
            ),
        )

        result = json.loads(response.text)

        return {
            "success": True,
            "data": result
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
