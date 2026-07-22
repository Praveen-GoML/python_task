from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from starlette.middleware.cors import CORSMiddleware

from api.ticket_router import router
from exceptions import TicketNotFoundException
from middleware.logging_middleware import logging_middleware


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
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.middleware("http")(logging_middleware)


app.include_router(router)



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