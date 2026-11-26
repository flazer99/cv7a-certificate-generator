import os
import re

import pandas as pd
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, StreamingResponse
from pydantic import BaseModel

from certificateGenerator import generate_certificate

DATA_PATH = os.getenv("CERT_DATA_PATH", "data/<EVENT>_participants.csv")
EMAIL_COLUMN = "Email"
TYPE_COLUMN_INDEX = 1
ALLOWED_ORIGINS = os.getenv("ALLOWED_ORIGINS", "*").split(",")


class RequestCert(BaseModel):
    name: str
    email: str


app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_methods=["POST"],
    allow_headers=["*"],
)

participants = pd.read_csv(DATA_PATH, index_col=False)


def error(status_code: int, message: str) -> JSONResponse:
    return JSONResponse(status_code=status_code, content={"error": True, "message": message})


def mark_claimed(email: str) -> None:
    global participants
    participants = participants[participants[EMAIL_COLUMN] != email]
    participants.to_csv(DATA_PATH, index=False)


@app.post("/requestCertificate")
async def request_certificate(req: RequestCert):
    try:
        matches = participants[participants[EMAIL_COLUMN] == req.email]
        if matches.empty:
            return error(400, "Invalid Email provided.")

        cert_type = int(matches.iloc[0, TYPE_COLUMN_INDEX])
        cert_img = generate_certificate(req.name, cert_type)
        mark_claimed(req.email)

        safe_name = re.sub(r"[^\w\- ]", "", req.name).strip() or "certificate"
        return StreamingResponse(
            cert_img,
            media_type="image/jpeg",
            headers={"Content-Disposition": f'attachment; filename="{safe_name}.jpeg"'},
        )
    except Exception as e:
        return error(500, str(e))
