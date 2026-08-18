from fastapi import Depends, status
from typing import List
from main import app
from schemas import PrescriptionCreateRequest, PrescriptionResponse
from storage import prescriptions_db
from dependencies import get_current_user, require_doctor


@app.post("/api/v1/prescriptions", response_model=PrescriptionResponse, status_code=status.HTTP_201_CREATED)
def create_prescription(request: PrescriptionCreateRequest, current_user: dict = Depends(require_doctor)):
    new_prescription = {
        "id": len(prescriptions_db) + 1,
        "doctor_username": current_user["username"],
        "patient_name": request.patient_name,
        "medicine": request.medicine,
        "dosage": request.dosage
    }
    prescriptions_db.append(new_prescription)
    return new_prescription


@app.get("/api/v1/prescriptions/view", response_model=List[PrescriptionResponse])
def view_prescriptions(current_user: dict = Depends(get_current_user)):
    return prescriptions_db
