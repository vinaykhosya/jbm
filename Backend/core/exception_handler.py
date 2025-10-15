# exceptions.py (or any file you want)

from fastapi.responses import JSONResponse
from fastapi import HTTPException, Request
from pydantic import ValidationError
from fastapi.exceptions import RequestValidationError
from pymongo.errors import (
    PyMongoError, DuplicateKeyError, OperationFailure,
    ConnectionFailure, ConfigurationError
)
from core.authentication import UnicornException
from beanie.exceptions import DocumentNotFound, CollectionWasNotInitialized
from core.logger import logger


class CustomException(Exception):
    def __init__(self, ex: Exception):
        self.ex = ex

    def get_response(self) -> JSONResponse:
        # MongoDB exceptions
        if isinstance(self.ex, DuplicateKeyError):
            message, status = "Duplicate key error in MongoDB.", 409
        elif isinstance(self.ex, OperationFailure):
            message, status = "Operation failure in MongoDB.", 500
        elif isinstance(self.ex, ConnectionFailure):
            message, status = "Failed to connect to MongoDB.", 503
        elif isinstance(self.ex, ConfigurationError):
            message, status = "MongoDB configuration error.", 500
        elif isinstance(self.ex, PyMongoError):
            message, status = "General MongoDB error.", 500

        # Beanie exceptions
        elif isinstance(self.ex, DocumentNotFound):
            message, status = "Requested document not found.", 404
        elif isinstance(self.ex, CollectionWasNotInitialized):
            message, status = "Collection was not initialized. Did you forget to call init_beanie()?", 500

        elif isinstance(self.ex, (ValidationError, RequestValidationError)):
            message, status = str(self.ex), 400
            logger.error(f"Validation error: {message}")

        elif isinstance(self.ex, HTTPException):
            message, status = self.ex.detail, self.ex.status_code
            logger.error(f"HTTP exception: {message}")

        elif isinstance(self.ex, ValueError):
            message, status = str(self.ex), 400
            logger.error(f"Value error: {message}")
            
        elif isinstance(self.ex, UnicornException):
            return JSONResponse(
                {"data": [], "status": "failed", "message": self.ex.message},
                status_code=self.ex.status_code
            ) 
            
        elif isinstance(self.ex, FileNotFoundError):
            return JSONResponse(
                {"data": [], "status": "failed", "message": f"Object ' not found in bucket "},
                status_code=404
            ) 
              

        else:
            message, status = str(self.ex), 500
            logger.error(f"Unexpected error: {message}")

        return JSONResponse(
            status_code=status,
            content={"data": [], "status": "failed", "message": message},
        )
