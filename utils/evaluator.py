import json
import os
from openai import OpenAI


def evaluate_submission_with_ai(criteria, instructions_text, submission_text):
    """
    Compares the student submission against rubric criteria using AI.
    Returns structured evaluation results.
    """
    if not criteria:
        return {"error": "No rubric criteria were provided."}

    if not submission_text or not submission_text.strip():
        return {"error": "No submission text was provided."}

    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        return {"error": "OPENAI_API_KEY is not set."}

    client = OpenAI(api_key=api_key)

    prompt = f"""
You are a strict but fair academic evaluator.

You will be given:
1. Assignment instructions
2. Rubric criteria
3. Student submission

Your job is to compare the submission against EACH rubric criterion.

Return ONLY valid JSON.
Do not include markdown.
Do not include explanations outside the JSON.

Use this exact format:
{{
  "results": [
    {{
      "criterion": "Criterion name",
      "status": "met",
      "score_estimate": 0,
      "max_score": 5,
      "reason": "Short explanation",
      "missing": ["Missing item 1", "Missing item 2"],
      "suggestions": ["Suggestion 1", "Suggestion 2"]
    }}
  ],
  "overall_summary": "Short overall summary",
  "overall_risk_areas": ["Risk 1", "Risk 2"]
}}

Rules:
- status must be one of: "met", "partially met", "missing"
- score_estimate must be an integer from 0 to 5
- be strict but fair
- use the submission text only
- do not assume missing content exists
- if something is not clearly present, mark it as partially met or missing

Assignment instructions:
\"\"\"
{instructions_text[:6000]}
\"\"\"

Rubric criteria:
{json.dumps(criteria, indent=2)}

Student submission:
\"\"\"
{submission_text[:12000]}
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
                "error": "AI response was not valid JSON.",
                "raw_output": raw_output
            }

    except Exception as e:
        return {"error": f"OpenAI API error: {e}"}