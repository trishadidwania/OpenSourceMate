import os
import json
import re
import google.generativeai as genai
from fastapi import HTTPException

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")

def clean_json_response(text):
    text = text.strip()
    text = re.sub(r"^```json", "", text)
    text = re.sub(r"^```", "", text)
    text = re.sub(r"```$", "", text)
    return json.loads(text.strip())


def generate_repo_summary(repo_name, repo_description, readme_content):
    if not GEMINI_API_KEY:
        raise HTTPException(
            status_code=500,
            detail="GEMINI_API_KEY is missing. Check backend/.env file."
        )

    prompt = f"""
You are an AI assistant for OpenSourceMate.

Analyze this GitHub repository.

Repository Name:
{repo_name}

Repository Description:
{repo_description}

README Content:
{readme_content[:6000]}

Return ONLY valid JSON.

Format:
{{
    "summary": "...",
    "purpose": "...",
    "tech_stack": ["..."],
    "difficulty": "Beginner"
}}

Rules:
- difficulty must be Beginner, Intermediate or Advanced
- Do not write anything outside JSON
- Keep explanations beginner friendly
"""

    try:
        response = model.generate_content(prompt)
        return clean_json_response(response.text)

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Gemini API error: {str(e)}"
        )