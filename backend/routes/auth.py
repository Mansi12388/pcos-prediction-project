from fastapi import APIRouter, Depends
from backend.auth import verify_firebase_token


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.get("/me")
def get_current_user(
    user=Depends(verify_firebase_token)
):

    return {
        "message": "Authentication successful",
        "uid": user.get("uid"),
        "email": user.get("email"),
        "email_verified": user.get(
            "email_verified",
            False
        )
    }