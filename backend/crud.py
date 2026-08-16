from sqlalchemy.orm import Session

from backend.models import PredictionHistory
from backend.schemas import PCOSPredictionRequest


def create_prediction_history(
    db: Session,
    data: PCOSPredictionRequest,
    prediction: int,
    probability: float,
    result: str
):

    record = PredictionHistory(

        age=data.age,

        weight=data.weight,

        height=data.height,

        bmi=data.bmi,

        pulse_rate=data.pulse_rate,

        cycle=data.cycle,

        cycle_length=data.cycle_length,

        marriage_status=data.marriage_status,

        pregnant=data.pregnant,

        abortions=data.abortions,

        weight_gain=data.weight_gain,

        hair_growth=data.hair_growth,

        skin_darkening=data.skin_darkening,

        hair_loss=data.hair_loss,

        pimples=data.pimples,

        fast_food=data.fast_food,

        regular_exercise=data.regular_exercise,

        prediction=prediction,

        probability=probability,

        result=result
    )

    db.add(record)

    db.commit()

    db.refresh(record)

    return record


def get_prediction_history(
    db: Session,
    limit: int = 50
):

    return (
        db.query(PredictionHistory)
        .order_by(
            PredictionHistory.created_at.desc()
        )
        .limit(limit)
        .all()
    )