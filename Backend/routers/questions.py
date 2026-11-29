
from typing import Literal

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import func

from models import Question
from schemas import QuestionResponse
from dependencies import get_db


router = APIRouter(
    prefix="/questions",
    tags=["Questions"]
)


@router.get("/", response_model=list[QuestionResponse])
def get_questions(
    topic: Literal["HTML", "CSS"] | None = None,
    difficulty: Literal["Easy", "Medium", "Hard"] | None = None,
    limit: int = Query(default=10, ge=1, le=40),
    db: Session = Depends(get_db)
):

    # Start a query on the questions table
    query = db.query(Question)

    # Filter questions by topic if provided
    if topic:
        query = query.filter(Question.topic == topic)

    # Filter questions by difficulty if provided
    if difficulty:
        query = query.filter(Question.difficulty == difficulty)

    # Randomly select the requested number of questions
    questions = query.order_by(
        func.rand()
    ).limit(limit).all()

    return questions
