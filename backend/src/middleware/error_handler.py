from fastapi import Request
from fastapi.responses import JSONResponse
import traceback

async def error_handler(request: Request, exc: Exception):
    """
    Global error handler for the application
    """
    print(f"Error occurred: {exc}")
    print(traceback.format_exc())

    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal Server Error",
            "message": str(exc) if isinstance(exc, (ValueError, TypeError)) else "An unexpected error occurred"
        }
    )