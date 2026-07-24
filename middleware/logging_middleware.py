import time

from fastapi import Request


async def logging_middleware(request: Request, call_next):

    start = time.time()

    response = await call_next(request)
    
    end = time.time()

    response.headers["X-Process-Time"] = str(end - start)

    print(
        f"{request.method} {request.url.path} "
        f"{end - start:.4f}s"
    )

    return response
