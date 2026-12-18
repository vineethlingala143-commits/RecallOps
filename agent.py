

import os
from dotenv import load_dotenv
from groq import Groq

from memory import recall_incidents, reflect_on_incidents

load_dotenv()

MODEL = "openai/gpt-oss-120b"


def analyze_incident(service, description, severity):

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY is missing in .env")

    # Retrieve similar incidents from SQLite
    memories = recall_incidents(service)

    memory_text = "\n".join(memories) if memories else (
        "No similar incidents were found in RecallOps memory."
    )

    # Identify patterns from saved incidents
    reflection = reflect_on_incidents(service)

    groq_client = Groq(api_key=api_key)

    prompt = f"""
    You are RecallOps, an AI incident intelligence assistant.

    Analyse this software incident.

    SERVICE:
    {service}

    INCIDENT DESCRIPTION:
    {description}

    SEVERITY:
    {severity}

    PREVIOUS INCIDENTS FROM SQLITE MEMORY:
    {memory_text}

    PATTERN REFLECTION:
    {reflection}

    Give your response in these sections:

    1. Incident Summary
    2. Possible Root Causes
    3. Recommended Investigation Steps
    4. Suggested Resolution
    5. Lessons From Previous Incidents
    6. Confidence and Limitations

    Important:
    - Never invent previous incidents.
    - Clearly distinguish facts from hypotheses.
    - Never claim a fix worked without recorded evidence.
    - Clearly identify recommendations requiring human verification.
    - Explain whether previous incidents are relevant.
    """

    response = groq_client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": "You are RecallOps, a careful software incident intelligence assistant."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2,
        max_completion_tokens=1500
    )

    return {
        "analysis": response.choices[0].message.content,
        "memories": memories,
        "reflection": reflection
    }
