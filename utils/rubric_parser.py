import json
from openai import OpenAI


def parse_rubric_with_ai(rubric_text):
    """
    Sends rubric text to OpenAI and asks for structured rubric criteria.
    """
    if not rubric_text or not rubric_text.strip():
        return {"error": "No rubric text provided."}

    client = OpenAI()

    prompt = f"""
You are an academic rubric parser.

Your job is to read a grading rubric and convert it into structured JSON.

Return ONLY valid JSON.
Do not include markdown.
Do not include explanations outside the JSON.

Use this exact format:
{{
  "criteria": [
    {{
      "name": "Criterion name",
      "description": "What this criterion means",
      "max_marks": 0
    }}
  ],
  "notes": "Any useful extra notes from the rubric"
}}

Rules:
- Extract each major grading criterion
- If marks are not clearly stated, use 0
- Keep descriptions short and clear
- Combine duplicate items if needed
- Return valid JSON only

Rubric text:
\"\"\"
{rubric_text[:15000]}
\"\"\"
"""

    try:
        response = client.responses.create(
            model="gpt-5",
            input=prompt
        )

        raw_output = response.output_text

        try:
            return json.loads(raw_output)
        except json.JSONDecodeError:
            return {
                "error": "The AI response was not valid JSON.",
                "raw_output": raw_output
            }

    except Exception as e:
        return {"error": f"OpenAI API error: {e}"}