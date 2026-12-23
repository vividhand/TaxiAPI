from pydantic import BaseModel, Field

class NewOrderSchema(BaseModel):
    driver_email: str = Field(min_length=1, max_length=50)
    location: str = Field(min_length=1, max_length=50)

class NewReviewSchema(BaseModel):
    driver_email: str = Field(min_length=1, max_length=50)
    order_id: int
    text: str = Field(min_length=10, max_length=200)