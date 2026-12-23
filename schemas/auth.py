from pydantic import BaseModel, Field

class RegisterSchema(BaseModel):
    fullname: str = Field(min_length=4, max_length=50)
    email: str = Field(min_length=1, max_length=50)
    password: str = Field(min_length=1, max_length=50)

class VerifyAccountSchema(BaseModel):
    token: str = Field(min_length=1, max_length=50)
    code: int

class LoginSchema(BaseModel):
    email: str = Field(min_length=1, max_length=50)
    password: str = Field(min_length=1, max_length=50)

class RefreshTokenSchema(BaseModel):
    refresh_token: str = Field(min_length=1, max_length=50)

class ResendEmailVerificationCodeSchema(BaseModel):
    email: str = Field(min_length=1, max_length=50)