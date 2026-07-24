from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from api.health_router import router as health_router
from api.ticket_router import router
from exceptions import TicketNotFoundException
from middleware.logging_middleware import logging_middleware
from api.aws.ai import router as ai_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Application Started")
    
    yield
    print("Application Stopped")


app = FastAPI(
    title="Ticket Management API",
    version="1.0.0",
    lifespan=lifespan
)


app.middleware("http")(logging_middleware)


app.include_router(router)
app.include_router(ai_router)

app.include_router(health_router)


@app.exception_handler(TicketNotFoundException)
async def ticket_exception_handler(
    request: Request,
    exc: TicketNotFoundException
):
    return JSONResponse(
        status_code=404,
        content={
            "message": f"Ticket {exc.ticket_id} not found"
        }
    )


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    print(f"[ERROR] {request.method} {request.url.path}: {exc}")
    return JSONResponse(
        status_code=500,
        content={"detail": str(exc)}
    )


# ── Root ──────────────────────────────────────────────────────────────────────
@app.get("/")
async def root():
    return {
        "message": "Welcome to Ticket Management API"
    }



@app.get("/health")
async def health():
    return {
        "status": "UP",
        "application": "Ticket Management",
        "version": "1.0.0"
    }