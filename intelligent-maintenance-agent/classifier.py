"""LLM-first classification with a transparent rules-based fallback."""

import os
from typing import Literal

from dotenv import load_dotenv
from pydantic import BaseModel, ConfigDict, Field

from prompt import build_prompt


load_dotenv()


Category = Literal["Electrical", "Mechanical", "Sensor", "Unknown"]
Priority = Literal["High", "Medium", "Low"]


class Classification(BaseModel):
    model_config = ConfigDict(extra="forbid")

    category: Category
    priority: Priority
    explanation: str = Field(min_length=3, max_length=500)
    method: Literal["gemini", "rules"] = "gemini"


def _rule_based_classification(complaint: str) -> Classification:
    """Conservative baseline using keyword matching."""

    text = complaint.lower()

    electrical = [
        "wiring", "wire", "short circuit", "electrical", "power failure",
        "fuse", "breaker", "sparking", "burning smell", "motor winding",
    ]

    sensor = [
        "sensor", "transducer", "thermocouple", "not displaying readings",
        "no readings", "incorrect reading", "reading is missing",
    ]

    mechanical = [
        "conveyor", "belt", "bearing", "gear", "shaft", "vibration",
        "unusual noise", "making noise", "leak", "jammed", "stuck",
    ]

    # High priority: safety risks and serious equipment failures
    high_priority = [
        "stopped", "shutdown", "shut down", "not running", "smoke",
        "fire", "sparking", "burning smell", "overheating", "overheated",
        "electric shock", "safety hazard", "dangerous", "wiring is damaged",
        "damaged wiring", "broken wire", "exposed wire", "short circuit",
        "power failure",
    ]

    # Medium priority: equipment performance problems
    medium_priority = [
        "reduced efficiency", "slow", "intermittent", "not responding",
        "not working properly", "unusual noise", "making noise",
        "vibration", "leak", "fault", "error",
    ]

    # Step 1: Identify category
    if any(term in text for term in sensor):
        category = "Sensor"

    elif any(term in text for term in electrical):
        category = "Electrical"

    elif any(term in text for term in mechanical):
        category = "Mechanical"

    else:
        category = "Unknown"

    # Step 2: Assign priority
    if any(term in text for term in high_priority):
        priority = "High"

    elif any(term in text for term in medium_priority):
        priority = "Medium"

    else:
        priority = "Low"

    # Step 3: Generate explanation
    explanation = (
        f"Rule-based assessment: category '{category}' was selected from "
        "recognised equipment/fault terms; priority reflects the reported "
        "safety risk, stoppage, or operational impact."
    )

    # Step 4: Return validated result
    return Classification(
        category=category,
        priority=priority,
        explanation=explanation,
        method="gemini" if os.getenv("GEMINI_API_KEY") else "rules"
    )


def classify_complaint(complaint: str) -> Classification:
    """Use Gemini when configured; otherwise use rule-based classification."""

    if not isinstance(complaint, str) or not complaint.strip():
        raise ValueError("Maintenance complaint cannot be empty.")

    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    model_name = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

    # If API key is missing, use rules
    if not api_key:
        result = _rule_based_classification(complaint)

        result.explanation += (
            " GEMINI_API_KEY is not configured, "
            "so no LLM call was made."
        )

        return result

    try:
        from google import genai
        from google.genai import types

        # Initialize Gemini client
        with genai.Client(api_key=api_key) as client:

            # Send complaint to Gemini
            response = client.models.generate_content(
                model=model_name,
                contents=build_prompt(complaint),
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    temperature=0.1,
                ),
            )

        # Validate Gemini's JSON response using Pydantic
        if not response.text:
            raise ValueError("Gemini returned an empty response.")

        classification = Classification.model_validate_json(
            response.text
        )

        # Ensure the method accurately identifies Gemini
        classification.method = "gemini"

        return Classification.model_validate(
            classification.model_dump()
        )

    except Exception as exc:

        print(
            f"Gemini API error: {type(exc).__name__}: {exc}"
        )

        fallback = os.getenv(
            "ENABLE_RULE_FALLBACK", "true"
        ).lower() in {"1", "true", "yes"}

        if fallback:

            result = _rule_based_classification(complaint)

            result.explanation += (
                f" Gemini was unavailable ({type(exc).__name__}); "
                "rules fallback was used."
            )

            return result

        raise RuntimeError(
            f"LLM classification failed: {exc}"
        ) from exc
