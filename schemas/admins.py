from pydantic import BaseModel, Field

class DriverManagementSchema(BaseModel):
    email: str = Field(min_length=1, max_length=50)
