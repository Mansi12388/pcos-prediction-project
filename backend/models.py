from datetime import datetime

from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Float
from sqlalchemy import Integer
from sqlalchemy import String

from backend.database import Base


class PredictionHistory(Base):

    __tablename__ = "prediction_history"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    age = Column(Float, nullable=False)

    weight = Column(Float, nullable=False)

    height = Column(Float, nullable=False)

    bmi = Column(Float, nullable=False)

    pulse_rate = Column(Float, nullable=False)

    cycle = Column(Integer, nullable=False)

    cycle_length = Column(
        Float,
        nullable=False
    )

    marriage_status = Column(
        Float,
        nullable=False
    )

    pregnant = Column(
        Integer,
        nullable=False
    )

    abortions = Column(
        Integer,
        nullable=False
    )

    weight_gain = Column(
        Integer,
        nullable=False
    )

    hair_growth = Column(
        Integer,
        nullable=False
    )

    skin_darkening = Column(
        Integer,
        nullable=False
    )

    hair_loss = Column(
        Integer,
        nullable=False
    )

    pimples = Column(
        Integer,
        nullable=False
    )

    fast_food = Column(
        Integer,
        nullable=False
    )

    regular_exercise = Column(
        Integer,
        nullable=False
    )

    prediction = Column(
        Integer,
        nullable=False
    )

    probability = Column(
        Float,
        nullable=False
    )

    result = Column(
        String(100),
        nullable=False
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )