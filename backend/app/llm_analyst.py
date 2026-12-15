import ollama
import json

from app.analyst import AnalystReport


MODEL = "llama3.2:3b"


def analyze_incident_with_ollama(incident):

    prompt = f"""
    You are an experienced cybersecurity analyst
    working in an AI Security Operations Center.

    Analyze the following security incident:

    {json.dumps(incident, default=str)}

    Provide the following information:

    1. Incident title
    2. Severity (High, Medium or Low)
    3. Explanation of the suspicious activity
    4. Recommended security actions
    5. Confidence score between 0 and 1

    Instructions:
    - Analyze only the provided information.
    - Do not invent missing evidence.
    - Explain why the activity is suspicious.
    - Give practical security recommendations.
    - Return a structured JSON response.
    """

    response = ollama.chat(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        format=AnalystReport.model_json_schema(),
        options={
            "temperature": 0
        }
    )

    result = response.message.content

    report = AnalystReport.model_validate_json(result)

    return report
