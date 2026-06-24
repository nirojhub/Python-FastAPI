"""
Project Name: AI-OpenAI-Whisper-STT
Author: Niroj Kumar Sahoo (nirojkumarsahoo55@gmail.com)
Copyright (c) 2026 Niroj Kumar Sahoo
License: MIT License 
Source: https://github.com/nirojhub/AI-OpenAI-Whisper-STT
Description: Main program that orchestrates the Whisper STT functionality.

"""

import time
from fastapi import Request


async def timing_middleware(request: Request, call_next):
    start = time.perf_counter()
    response = await call_next(request)
    response.headers["X-Process-Time"] = f"{time.perf_counter() - start:.4f}s"
    return response
