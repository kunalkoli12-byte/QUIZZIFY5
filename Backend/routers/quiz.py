
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import SessionLocal
from models import User, Question, QuizAttempt, AttemptAnswer
from schemas import QuizSubmitRequest, QuizResultResponse, QuizHistoryItem, QuizHistoryDetailResponse
from dependencies import get_db, get_current_user


router = APIRouter(
    prefix="/quiz",
    tags=["Quiz"]
)


@router.post(
    "/submit",
    response_model=QuizResultResponse
)
def submit_quiz(
    submission: QuizSubmitRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    # Extract submitted answers
    submitted_answers = submission.answers

    # Get all submitted question IDs
    question_ids = [
        answer.question_id
        for answer in submitted_answers
    ]

    # Prevent duplicate question IDs
    if len(question_ids) != len(set(question_ids)):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Duplicate question IDs are not allowed"
        )

    # Retrieve questions from MySQL
    questions = db.query(Question).filter(
        Question.question_id.in_(question_ids)
    ).all()

    # Ensure every submitted question exists
    if len(questions) != len(question_ids):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="One or more questions do not exist"
        )

    # Create a lookup dictionary
    question_map = {
        question.question_id: question
        for question in questions
    }

    # Calculate score on the backend
    score = 0
    review_answers = []

    for answer in submitted_answers:

        question = question_map[answer.question_id]

        is_correct = (
            answer.selected_option == question.correct_option
        )

        if is_correct:
            score += 1

        review_answers.append({
            "question_id": question.question_id,
            "selected_option": answer.selected_option,
            "correct_option": question.correct_option,
            "is_correct": is_correct,
            "explanation": question.explanation
        })

    # Calculate percentage
    total_questions = len(submitted_answers)

    percentage = round(
        (score / total_questions) * 100,
        2
    )

    # Create quiz attempt record
    attempt = QuizAttempt(
        user_id=current_user.user_id,
        total_questions=total_questions,
        score=score,
        percentage=percentage
    )

    db.add(attempt)

    # Generate attempt_id before saving answer records
    db.flush()

    # Save each submitted answer
    for answer in submitted_answers:

        question = question_map[answer.question_id]

        is_correct = (
            answer.selected_option == question.correct_option
        )

        attempt_answer = AttemptAnswer(
            attempt_id=attempt.attempt_id,
            question_id=question.question_id,
            selected_option=answer.selected_option,
            is_correct=is_correct
        )

        db.add(attempt_answer)

    # Save everything together
    try:
        db.commit()

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Could not save quiz result"
        )

    # Return final result
    return {
        "attempt_id": attempt.attempt_id,
        "total_questions": total_questions,
        "score": score,
        "percentage": percentage,
        "answers": review_answers
    }



# Get all quiz attempts of the logged-in user
@router.get(
    "/history",
    response_model=list[QuizHistoryItem]
)
def get_quiz_history(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    attempts = db.query(QuizAttempt).filter(
        QuizAttempt.user_id == current_user.user_id
    ).order_by(
        QuizAttempt.attempted_at.desc()
    ).all()

    return attempts


# Get details of one particular quiz attempt
@router.get(
    "/history/{attempt_id}",
    response_model=QuizHistoryDetailResponse
)
def get_quiz_history_detail(
    attempt_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    # Find an attempt belonging to the logged-in user
    attempt = db.query(QuizAttempt).filter(
        QuizAttempt.attempt_id == attempt_id,
        QuizAttempt.user_id == current_user.user_id
    ).first()

    if attempt is None:
        raise HTTPException(
            status_code=404,
            detail="Quiz attempt not found"
        )

    # Retrieve all answers belonging to this attempt
    answers = db.query(AttemptAnswer).filter(
        AttemptAnswer.attempt_id == attempt_id
    ).all()

    # Build the detailed answer response
    answer_details = []

    for answer in answers:

        question = db.query(Question).filter(
            Question.question_id == answer.question_id
        ).first()

        answer_details.append({
            "question_id": question.question_id,
            "question_text": question.question_text,
            "topic": question.topic,
            "selected_option": answer.selected_option,
            "correct_option": question.correct_option,
            "is_correct": answer.is_correct,
            "explanation": question.explanation
        })

    return {
        "attempt_id": attempt.attempt_id,
        "total_questions": attempt.total_questions,
        "score": attempt.score,
        "percentage": attempt.percentage,
        "attempted_at": attempt.attempted_at,
        "answers": answer_details
    }
