from fastapi import FastAPI

app = FastAPI(title="MedCare E-Prescription API")

import auth_routes
import prescription_routes
