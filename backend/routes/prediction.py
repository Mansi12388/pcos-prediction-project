from pathlib import Path

import joblib
import pandas as pd

from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from backend.crud import create_prediction_history
from backend.database import get_db
from backend.schemas import (
    PCOSPredictionRequest,
    PCOSPredictionResponse
)


router = APIRouter(
    prefix="/prediction",
    tags=["Prediction"]
)


# ============================================================
# MODEL PATHS
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[2]

MODEL_PATH = (
    BASE_DIR
    / "model"
    / "pcos_model.pkl"
)

METADATA_PATH = (
    BASE_DIR
    / "model"
    / "pcos_model_metadata.pkl"
)


# ============================================================
# LOAD MODEL
# ============================================================

try:

    model = joblib.load(
        MODEL_PATH
    )

    metadata = joblib.load(
        METADATA_PATH
    )

    print(
        "✓ PCOS model loaded successfully."
    )

except Exception as e:

    model = None

    metadata = None

    print(
        "❌ Model loading failed:",
        e
    )


# ============================================================
# PREDICTION
# ============================================================

@router.post(
    "/predict",
    response_model=PCOSPredictionResponse
)
def predict_pcos(
    data: PCOSPredictionRequest,
    db: Session = Depends(get_db)
):

    if model is None:

        raise HTTPException(
            status_code=500,
            detail="PCOS model could not be loaded."
        )


    # --------------------------------------------------------
    # Convert API input to training feature names
    # --------------------------------------------------------

    input_data = {

        "Age (yrs)": data.age,

        "Weight (Kg)": data.weight,

        "Height(Cm)": data.height,

        "BMI": data.bmi,

        "Pulse rate(bpm)": data.pulse_rate,

        "Cycle(R/I)": data.cycle,

        "Cycle length(days)": data.cycle_length,

        "Marraige Status (Yrs)": (
            data.marriage_status
        ),

        "Pregnant(Y/N)": data.pregnant,

        "No. of abortions": data.abortions,

        "Weight gain(Y/N)": data.weight_gain,

        "hair growth(Y/N)": data.hair_growth,

        "Skin darkening (Y/N)": (
            data.skin_darkening
        ),

        "Hair loss(Y/N)": data.hair_loss,

        "Pimples(Y/N)": data.pimples,

        "Fast food (Y/N)": data.fast_food,

        "Reg.Exercise(Y/N)": (
            data.regular_exercise
        )
    }


    input_df = pd.DataFrame(
        [input_data]
    )


    # --------------------------------------------------------
    # Prediction
    # --------------------------------------------------------

    try:

        prediction = int(
            model.predict(input_df)[0]
        )

        probability = float(
            model.predict_proba(
                input_df
            )[0][1]
        )

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(e)}"
        )


    # --------------------------------------------------------
    # Result
    # --------------------------------------------------------

    if prediction == 1:

        result = (
            "Higher predicted PCOS risk"
        )

    else:

        result = (
            "Lower predicted PCOS risk"
        )


    # --------------------------------------------------------
    # Save prediction to MySQL
    # --------------------------------------------------------

    try:

        create_prediction_history(
            db=db,
            data=data,
            prediction=prediction,
            probability=probability,
            result=result
        )

    except Exception as e:

        db.rollback()

        raise HTTPException(
            status_code=500,
            detail=(
                f"Prediction generated but "
                f"database save failed: {str(e)}"
            )
        )


    # --------------------------------------------------------
    # Response
    # --------------------------------------------------------

    return PCOSPredictionResponse(

        prediction=prediction,

        probability=round(
            probability,
            4
        ),

        result=result,

        message=(
            "This is an ML-based screening "
            "estimate and is not a medical diagnosis."
        )
    )