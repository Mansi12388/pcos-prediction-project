from fastapi import Header, HTTPException
from firebase_admin import auth
from .firebase_config import *


def verify_firebase_token(
    authorization: str = Header(None)
):
    """
    Verify Firebase ID token sent by the frontend.

    Expected header:

    Authorization: Bearer <firebase_id_token>
    """

    if not authorization:
        raise HTTPException(
            status_code=401,
            detail="Authorization header is missing"
        )

    if not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=401,
            detail="Invalid authorization format"
        )

    token = authorization.split("Bearer ")[1]

    try:

        decoded_token = auth.verify_id_token(token)

        return decoded_token

    except Exception:

        raise HTTPException(
            status_code=401,
            detail="Invalid or expired Firebase token"
        )