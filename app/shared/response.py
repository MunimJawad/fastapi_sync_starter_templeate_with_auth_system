from pydantic import BaseModel
from typing import Generic, Optional, TypeVar

T = TypeVar("T")

class APIResponse(BaseModel, Generic[T]):
    success: bool = True
    message: str  = "Data fetched successfully"
    data: Optional[T] = None

class APIError(BaseModel, Generic[T]):
    success: bool = False
    message: str  = "Something went wrong"
    data: Optional[T] = None