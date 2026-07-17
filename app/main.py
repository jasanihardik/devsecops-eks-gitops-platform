import time
from collections.abc import Callable

import structlog
from fastapi import FastAPI, Request, Response
from prometheus_client import Counter, Histogram, make_asgi_app

from app.api.routes import router as items_router
from app.core.config import settings
from app.core.logging import configure_logging
from app.core.telemetry import configure_tracing

configure_logging()
log = structlog.get_logger()

REQUEST_COUNT = Counter(
    "http_requests_total",
    "Total HTTP requests",
    ["method", "path", "status"],
)

REQUEST_LATENCY = Histogram(
    "http_request_duration_seconds",
    "HTTP request latency in seconds",
    ["method", "path"],
)

app = FastAPI(title="DevSecOps API", version=settings.version)
configure_tracing(app)
app.include_router(items_router)
app.mount("/metrics", make_asgi_app())


@app.middleware("http")
async def metrics_middleware(request: Request, call_next: Callable) -> Response:
    start = time.time()
    status_code = "500"
    path = request.url.path
    try:
        response = await call_next(request)
        status_code = str(response.status_code)
        return response
    finally:
        REQUEST_COUNT.labels(request.method, path, status_code).inc()
        REQUEST_LATENCY.labels(request.method, path).observe(time.time() - start)
        log.info(
            "request_completed",
            method=request.method,
            path=path,
            status=status_code,
            duration_ms=round((time.time() - start) * 1000, 2),
        )


@app.get("/health", tags=["platform"])
def health() -> dict[str, str]:
    return {"status": "ok", "service": settings.service_name}


@app.get("/ready", tags=["platform"])
def ready() -> dict[str, str]:
    return {"status": "ready", "environment": settings.environment}


@app.get("/version", tags=["platform"])
def version() -> dict[str, str]:
    return {"version": settings.version}
