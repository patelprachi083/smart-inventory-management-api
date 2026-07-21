"""
Application Middleware

Responsibilities:
1. Request Logging
2. Response Time
3. Request ID
4. Security Headers
5. Exception Logging
"""

import logging
import time
import uuid

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse

# Configure Logger
logger = logging.getLogger("inventory")


class LoggingMiddleware(BaseHTTPMiddleware):

    async def dispatch(
        self,
        request: Request,
        call_next
    ):

        request_id = str(uuid.uuid4())

        start_time = time.perf_counter()

        logger.info(
            f"[{request_id}] "
            f"Request Started | "
            f"{request.method} "
            f"{request.url.path}"
        )

        try:

            response = await call_next(request)

        except Exception as e:

            logger.exception(
                f"[{request_id}] "
                f"Unhandled Exception : {str(e)}"
            )

            return JSONResponse(

                status_code=500,

                content={

                    "success": False,

                    "message": "Internal Server Error"

                }

            )

        process_time = time.perf_counter() - start_time

        logger.info(

            f"[{request_id}] "

            f"Request Completed | "

            f"Status={response.status_code} "

            f"Time={process_time:.4f}s"

        )

        # ==========================
        # Custom Response Headers
        # ==========================

        response.headers["X-Request-ID"] = request_id

        response.headers["X-Process-Time"] = f"{process_time:.4f}"

        # ==========================
        # Security Headers
        # ==========================

        response.headers["X-Content-Type-Options"] = "nosniff"

        response.headers["X-Frame-Options"] = "DENY"

        response.headers["Referrer-Policy"] = "same-origin"

        response.headers["Permissions-Policy"] = (
            "geolocation=(), microphone=(), camera=()"
        )

        response.headers["X-XSS-Protection"] = "1; mode=block"

        return response