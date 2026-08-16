from __future__ import annotations

import asyncio
import time
from pathlib import Path
from typing import Any
from uuid import uuid4

from app.services.ocr_service import extract_text
from app.services.report_parser import parse_report
from app.services.interpretation_service import interpret_report
from app.services.ai_service import analyze_report as analyze_with_ai


# In-memory progress tracking
_progress: dict[str, dict[str, Any]] = {}


def get_progress(task_id: str) -> dict[str, Any] | None:
    return _progress.get(task_id)


def set_progress(task_id: str, percent: int, stage: str):
    _progress[task_id] = {
        "percent": percent,
        "stage": stage,
        "timestamp": time.time(),
    }


def clear_progress(task_id: str):
    _progress.pop(task_id, None)


def create_task() -> str:
    task_id = str(uuid4())
    set_progress(task_id, 0, "queued")
    return task_id


def analyze_uploaded_report(
    file_path: str | Path,
    task_id: str | None = None,
) -> dict[str, Any]:

    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Report file not found: {path}")

    # STEP 1: OCR (0% -> 40%)
    if task_id:
        set_progress(task_id, 5, "Starting OCR extraction...")

    extracted_text = extract_text(path)

    if task_id:
        set_progress(task_id, 40, "OCR complete")

    if not extracted_text.strip():
        if task_id:
            set_progress(task_id, 100, "done")
        return {
            "success": False,
            "error": "No readable text could be extracted from the uploaded report.",
            "extracted_text": "",
            "results": [],
            "summary": {
                "total_detected": 0,
                "reliably_extracted": 0,
                "normal": 0,
                "low": 0,
                "high": 0,
                "needs_review": 0,
            },
            "ai_analysis": None,
        }

    # STEP 2: Parse (40% -> 55%)
    if task_id:
        set_progress(task_id, 45, "Parsing lab values...")

    parsed_results = parse_report(extracted_text)

    if task_id:
        set_progress(task_id, 55, "Parsing complete")

    # STEP 3: Interpret (55% -> 65%)
    if task_id:
        set_progress(task_id, 58, "Interpreting results...")

    interpreted = interpret_report(parsed_results)
    results = interpreted.get("results", [])
    summary = interpreted.get("summary", {})

    if task_id:
        set_progress(task_id, 65, "Interpretation complete")

    # STEP 4: AI Analysis (65% -> 95%)
    if task_id:
        set_progress(task_id, 68, "Running AI analysis...")

    ai_analysis = analyze_with_ai(results)

    if task_id:
        set_progress(task_id, 95, "AI analysis complete")

    # STEP 5: Done
    if task_id:
        set_progress(task_id, 100, "done")

    return {
        "success": True,
        "extracted_text": extracted_text,
        "results": results,
        "summary": summary,
        "ai_analysis": ai_analysis,
    }


def analyze_report(
    file_path: str | Path,
    task_id: str | None = None,
) -> dict[str, Any]:
    return analyze_uploaded_report(file_path, task_id)
