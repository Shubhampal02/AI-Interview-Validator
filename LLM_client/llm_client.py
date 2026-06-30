import os
import json

from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()



client = OpenAI(
    api_key=os.getenv("OPEN_ROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

MODEL = os.getenv("MODEL_NAME")


def generate_topics(prompt):
    
    response = client.responses.create(
        model=MODEL,
        input=prompt
    )

    topics = response.output_text.strip()

    return topics


def validate_topics(prompt):

    response = client.responses.create(
        model=MODEL,
        input=prompt
    )

    result = response.output_text.strip()

    try:
        return json.loads(result)

    except json.JSONDecodeError:
        return {
            "verified": False,
            "accuracy": 0,
            "reason": "LLM returned an invalid JSON response."
        }