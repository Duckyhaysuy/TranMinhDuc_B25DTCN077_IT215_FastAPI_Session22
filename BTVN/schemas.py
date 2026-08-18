from pydantic import BaseModel
from typing import Literal


class RegisterRequest(BaseModel):
    username: str
    password: str
    role: Literal["doctor", "pharmacist"]


class RegisterResponse(BaseModel):
    username: str
    role: str


class LoginRequest(BaseModel):
    username: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str


class PrescriptionCreateRequest(BaseModel):
    patient_name: str
    medicine: str
    dosage: str


class PrescriptionResponse(BaseModel):
    id: int
    doctor_username: str
    patient_name: str
    medicine: str
    dosage: str
