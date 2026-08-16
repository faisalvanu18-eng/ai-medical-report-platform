from __future__ import annotations

import json
import os
from typing import Any

from google import genai
from google.genai import types


GEMINI_MODEL = "gemini-3.1-flash-lite"


SYSTEM_INSTRUCTION = """You explain lab result abnormalities simply and safely.
Rules: No diagnosis. No prescriptions. No inventing values. Use only supplied data.
Describe causes/symptoms as possibilities, not conclusions. Encourage doctor consultation for concerns."""


def _get_client() -> genai.Client:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY environment variable is not set.")
    return genai.Client(api_key=api_key)


def _abnormal_results(results: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Only send abnormal/review results to Gemini."""
    abnormal = []
    for r in results:
        status = str(r.get("status", "")).upper()
        if status in {"LOW", "HIGH", "NEEDS_REVIEW"} or r.get("needs_review"):
            abnormal.append({
                "test_name": r.get("test_name"),
                "value": r.get("value"),
                "unit": r.get("unit"),
                "reference_range": r.get("reference_range"),
                "status": r.get("status"),
            })
    return abnormal


def _build_prompt(abnormal_results: list[dict[str, Any]]) -> str:
    data = json.dumps(abnormal_results, ensure_ascii=False)

    return f"""Abnormal lab results:
{data}

Return JSON:
{{
  "summary": "1-2 sentence overall summary",
  "results": [
    {{
      "test_name": "exact name",
      "status": "LOW|HIGH|NEEDS_REVIEW",
      "value": value,
      "unit": "unit",
      "reference_range": "range",
      "explanation": "1-2 sentences what this means",
      "possible_symptoms": ["symptom1"],
      "possible_causes": ["cause1"],
      "what_to_do": ["action1"],
      "precautions": ["precaution1"],
      "what_to_avoid": ["avoid1"],
      "when_to_see_doctor": ["reason1"],
      "urgent_warning_signs": ["sign1 or empty array"]
    }}
  ],
  "general_precautions": ["precaution1"],
  "medical_disclaimer": "Brief disclaimer"
}}

Keep each array to 2-4 items max. Be concise. No markdown."""


def analyze_report(results: list[dict[str, Any]]) -> dict[str, Any]:
    """Analyze abnormal results with Gemini. Returns structured AI analysis."""

    abnormal_results = _abnormal_results(results)

    if not abnormal_results:
        return {
            "enabled": True,
            "ai_used": False,
            "model": GEMINI_MODEL,
            "overall_summary": "All results are within normal ranges.",
            "results": [],
            "general_precautions": [],
            "medical_disclaimer": "For informational purposes only. Consult a healthcare professional.",
        }

    client = _get_client()
    prompt = _build_prompt(abnormal_results)

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTION,
            temperature=0.1,
            max_output_tokens=2048,
            response_mime_type="application/json",
        ),
    )

    if not response.text:
        raise RuntimeError("Gemini returned an empty response.")

    try:
        parsed = json.loads(response.text)
    except json.JSONDecodeError as exc:
        raise RuntimeError("Gemini returned invalid JSON.") from exc

    if not isinstance(parsed, dict):
        raise RuntimeError("Gemini response was not a JSON object.")

    # Normalize response keys
    result = {
        "enabled": True,
        "ai_used": True,
        "model": GEMINI_MODEL,
        "overall_summary": parsed.get("summary") or parsed.get("overall_summary", ""),
        "results": parsed.get("results", []),
        "general_precautions": parsed.get("general_precautions", []),
        "medical_disclaimer": parsed.get(
            "medical_disclaimer",
            "For informational purposes only. Consult a healthcare professional.",
        ),
    }

    return result
