from typing import List

from fastapi import APIRouter
from fastapi import Depends
from fastapi import Query

from sqlalchemy.orm import Session

from backend.crud import get_prediction_history
from backend.database import get_db
from backend.schemas import HistoryResponse


router = APIRouter(
    prefix="/history",
    tags=["History"]
)


@router.get(
    "/",
    response_model=List[HistoryResponse]
)
def history(
    limit: int = Query(
        default=50,
        ge=1,
        le=100
    ),
    db: Session = Depends(get_db)
):

    records = get_prediction_history(
        db=db,
        limit=limit
    )

    return records