from __future__ import annotations

import asyncio
import json
from pathlib import Path
from uuid import uuid4
from concurrent.futures import ThreadPoolExecutor

from fastapi import APIRouter, File, HTTPException, UploadFile
from fastapi.responses import StreamingResponse

from app.services.analysis_service import (
    analyze_report,
    create_task,
    get_progress,
    clear_progress,
    set_progress,
)

router = APIRouter(prefix="/api/reports", tags=["Reports"])

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_EXTENSIONS = {".pdf", ".png", ".jpg", ".jpeg", ".webp"}
MAX_FILE_SIZE = 20 * 1024 * 1024  # 20 MB

_executor = ThreadPoolExecutor(max_workers=2)


@router.post("/upload")
async def upload_report(file: UploadFile = File(...)):
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file was provided.")

    extension = Path(file.filename).suffix.lower()
    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Unsupported file type. Upload PDF, PNG, JPG, JPEG, or WEBP.",
        )

    content = await file.read()
    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(status_code=413, detail="File too large. Max 20 MB.")

    report_id = str(uuid4())
    safe_filename = f"{report_id}{extension}"
    file_path = UPLOAD_DIR / safe_filename
    file_path.write_bytes(content)

    # Create progress task
    task_id = create_task()

    try:
        # Run analysis in thread pool to not block the event loop
        loop = asyncio.get_event_loop()
        analysis = await loop.run_in_executor(
            _executor,
            analyze_report,
            str(file_path),
            task_id,
        )
    except Exception as exc:
        if file_path.exists():
            file_path.unlink()
        clear_progress(task_id)
        raise HTTPException(
            status_code=500,
            detail=f"Report processing failed: {str(exc)}",
        ) from exc
    finally:
        clear_progress(task_id)

    return {
        "success": True,
        "status": "processed",
        "report_id": report_id,
        "original_filename": file.filename,
        "stored_filename": safe_filename,
        "file_size": len(content),
        "file_type": extension,
        "analysis": analysis,
    }


@router.post("/upload-with-progress")
async def upload_report_with_progress(file: UploadFile = File(...)):
    """
    Upload and return a task_id. Use /progress/{task_id} SSE to track.
    Returns the analysis result when complete.
    """
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file was provided.")

    extension = Path(file.filename).suffix.lower()
    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Unsupported file type. Upload PDF, PNG, JPG, JPEG, or WEBP.",
        )

    content = await file.read()
    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(status_code=413, detail="File too large. Max 20 MB.")

    report_id = str(uuid4())
    safe_filename = f"{report_id}{extension}"
    file_path = UPLOAD_DIR / safe_filename
    file_path.write_bytes(content)

    task_id = create_task()

    try:
        loop = asyncio.get_event_loop()
        analysis = await loop.run_in_executor(
            _executor,
            analyze_report,
            str(file_path),
            task_id,
        )
    except Exception as exc:
        if file_path.exists():
            file_path.unlink()
        clear_progress(task_id)
        raise HTTPException(
            status_code=500,
            detail=f"Report processing failed: {str(exc)}",
        ) from exc
    finally:
        clear_progress(task_id)

    return {
        "success": True,
        "status": "processed",
        "report_id": report_id,
        "original_filename": file.filename,
        "stored_filename": safe_filename,
        "file_size": len(content),
        "file_type": extension,
        "task_id": task_id,
        "analysis": analysis,
    }


@router.get("/progress/{task_id}")
async def progress_stream(task_id: str):
    """SSE endpoint for real-time progress updates."""

    async def event_generator():
        last_percent = -1
        stale_count = 0

        while True:
            progress = get_progress(task_id)

            if progress is None:
                # Task completed or doesn't exist
                yield f"data: {json.dumps({'percent': 100, 'stage': 'done'})}\n\n"
                break

            percent = progress["percent"]
            stage = progress["stage"]

            if percent != last_percent:
                yield f"data: {json.dumps({'percent': percent, 'stage': stage})}\n\n"
                last_percent = percent
                stale_count = 0
            else:
                stale_count += 1

            if percent >= 100:
                break

            # Timeout after 120 seconds of no change
            if stale_count > 240:
                yield f"data: {json.dumps({'percent': -1, 'stage': 'timeout'})}\n\n"
                break

            await asyncio.sleep(0.5)

    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",
        },
    )
