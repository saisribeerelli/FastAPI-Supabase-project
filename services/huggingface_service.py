import os
import requests

HUGGINGFACE_API_KEY = os.getenv("HUGGINGFACE_API_KEY")
HF_API_URL = "https://api-inference.huggingface.co/models/distilbert-base-uncased"


def extract_resume_data(text: str):
    # Dummy extractor (mocked structured output)
    return {
        "education": {"degree": "B.Tech", "year": "2023"},
        "experience": {"years": 1, "companies": ["ABC Tech"]},
        "skills": ["Python", "Django", "SQL", "HTML", "CSS"],
        "projects": ["Portfolio Website", "API Project"],
        "certifications": ["Python Basics"],
        "hobbies": ["Reading", "Coding"],
        "introduction": text[:300]
    }


def answer_question(candidate_data, question):
    context = " ".join(f"{k}: {v}" for k, v in candidate_data.items())
    payload = {"inputs": {"question": question, "context": context}}
    headers = {"Authorization": f"Bearer {HUGGINGFACE_API_KEY}"}

    response = requests.post(HF_API_URL, headers=headers, json=payload)
    try:
        return response.json()[0]["answer"]
    except Exception:
        return "Unable to answer from available data."
