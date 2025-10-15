import os
import time
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware

from core.container import Container
from core.exception_handler import CustomException
from core.logger import logger, update_log_handler
from router.routes import init_routes
from configs.config import Settings


user_env = os.environ.get("env", "local")
logger.info(f"Running in {user_env} environment.")
print(f"Running in {user_env} environment.")

# Load settings based on the environment
Settings.env = user_env

description = """
                 A BACKEND SERVICE FOR CANTEEN MANAGEMENT SYSTEM.
              """
# summary = "Backend Service For Canteen Management System"
version = "0.0.0.1"
swagger_docs_url = "/swagger-docs"
re_docs_url = "/re-docs"

title = "CANTEEN MANAGEMENT SYSTEM"

container =Container()

@asynccontextmanager
async def lifespan(app: FastAPI):
    await container.mongo_db().init()
    init_routes(app)
    logger.info("Routes initialized.")
    
    yield
    container.mongo_db().close()



app = FastAPI(lifespan=lifespan,
            description=description,
            # summary=summary,
            version=version,
            redoc_url=re_docs_url,
            docs_url=swagger_docs_url,
            title=title,
            container=container
            )


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.exception_handler(CustomException)
async def custom_exception_handler(request: Request, exc: CustomException):
    return exc.get_response()

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):

    return CustomException(exc).get_response()

@app.exception_handler(Exception)
async def generic_exception_handler(request: Request, exc: Exception):
    return CustomException(exc).get_response()


# This is a middleware to show the request total time taken
@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    update_log_handler()
    logger.info(
        f"------------------------------------ {request.method} - {request.url.path} ------------------------------------")
    start_time = time.perf_counter()
    response = await call_next(request)
    process_time = time.perf_counter() - start_time
    response.headers["Request-Process-Time"] = str(process_time)
    return response


@app.get('/')
def home():
    return {"message": "Welcome To The FastAPI Backend For Canteen Management System"}