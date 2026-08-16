from datetime import datetime

from pydantic import BaseModel
from pydantic import Field


# ============================================================
# PREDICTION REQUEST
# ============================================================

class PCOSPredictionRequest(BaseModel):

    age: float = Field(..., ge=10, le=70)

    weight: float = Field(
        ...,
        ge=25,
        le=250
    )

    height: float = Field(
        ...,
        ge=100,
        le=220
    )

    bmi: float = Field(
        ...,
        ge=10,
        le=80
    )

    pulse_rate: float = Field(
        ...,
        ge=30,
        le=200
    )

    cycle: int = Field(
        ...,
        ge=0,
        le=10
    )

    cycle_length: float = Field(
        ...,
        ge=10,
        le=120
    )

    marriage_status: float = Field(
        ...,
        ge=0
    )

    pregnant: int = Field(
        ...,
        ge=0,
        le=1
    )

    abortions: int = Field(
        ...,
        ge=0
    )

    weight_gain: int = Field(
        ...,
        ge=0,
        le=1
    )

    hair_growth: int = Field(
        ...,
        ge=0,
        le=1
    )

    skin_darkening: int = Field(
        ...,
        ge=0,
        le=1
    )

    hair_loss: int = Field(
        ...,
        ge=0,
        le=1
    )

    pimples: int = Field(
        ...,
        ge=0,
        le=1
    )

    fast_food: int = Field(
        ...,
        ge=0,
        le=1
    )

    regular_exercise: int = Field(
        ...,
        ge=0,
        le=1
    )


# ============================================================
# PREDICTION RESPONSE
# ============================================================

class PCOSPredictionResponse(BaseModel):

    prediction: int

    probability: float

    result: str

    message: str


# ============================================================
# HISTORY RESPONSE
# ============================================================

class HistoryResponse(BaseModel):

    id: int

    age: float

    weight: float

    height: float

    bmi: float

    prediction: int

    probability: float

    result: str

    created_at: datetime

    class Config:
        from_attributes = True