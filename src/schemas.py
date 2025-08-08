# pt validare si serializare cu pydantic
from pydantic import BaseModel, Field

class PowerRequest(BaseModel):
    base: float = Field(..., description="baza ridicata la putere")
    exponent: float = Field(..., description="exponentul")

class FibRequest(BaseModel):
    n: int = Field(..., ge=0, description="indicele lui Fibonacci (>=0)")

class FactRequest(BaseModel):
    n: int = Field(..., ge=0, description="numarul pentru factorial (>=0)")

class ResultResponse(BaseModel):
    operation: str
    input: dict
    result: float
