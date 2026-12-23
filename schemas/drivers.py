from pydantic import BaseModel, Field

class VerifyOrderSchema(BaseModel):
    order_token: str = Field(min_length=1)
    code: int

class CompleteOrderSchema(BaseModel):
    order_id: int