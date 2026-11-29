
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, EmailStr, Field, ConfigDict


from typing import Literal
from pydantic import BaseModel, Field, ConfigDict


# ==========================================
# 1. USER SCHEMAS
# ==========================================

class UserCreate(BaseModel):

    name: str = Field(min_length=2, max_length=100)

    email: EmailStr

    password: str = Field(min_length=8, max_length=128)


class UserResponse(BaseModel):

    user_id: int

    name: str

    email: EmailStr

    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class LoginRequest(BaseModel):

    email: EmailStr

    password: str


# ==========================================
# 2. QUESTION SCHEMAS
# ==========================================

class QuestionResponse(BaseModel):

    question_id: int

    question_text: str

    topic: str

    difficulty: str 

    option_a: str

    option_b: str

    option_c: str

    option_d: str

    model_config = ConfigDict(from_attributes=True)


class QuestionReviewResponse(QuestionResponse):

    correct_option: Literal["A", "B", "C", "D"]

    explanation: str


# ==========================================
# 3. QUIZ SUBMISSION SCHEMAS
# ==========================================

class AnswerSubmission(BaseModel):

    question_id: int

    selected_option: Literal["A", "B", "C", "D"]


class QuizSubmitRequest(BaseModel):

    answers: list[AnswerSubmission]


# ==========================================
# 4. QUIZ RESULT SCHEMAS
# ==========================================

class QuizResultResponse(BaseModel):

    attempt_id: int

    total_questions: int

    score: int

    percentage: float

    attempted_at: datetime

    model_config = ConfigDict(from_attributes=True)


class QuizHistoryResponse(BaseModel):

    attempts: list[QuizResultResponse]







# One answer submitted by the user
class AnswerSubmission(BaseModel):

    question_id: int = Field(gt=0)

    selected_option: Literal["A", "B", "C", "D"]


# Complete quiz submission
class QuizSubmitRequest(BaseModel):

    answers: list[AnswerSubmission] = Field(
        min_length=1,
        max_length=40
    )


# Review of one submitted answer
class AnswerReviewResponse(BaseModel):

    question_id: int

    selected_option: str

    correct_option: str

    is_correct: bool

    explanation: str


# Final quiz result
class QuizResultResponse(BaseModel):

    attempt_id: int

    total_questions: int

    score: int

    percentage: float

    answers: list[AnswerReviewResponse]






# One quiz attempt in the history list
class QuizHistoryItem(BaseModel):

    attempt_id: int
    total_questions: int
    score: int
    percentage: float
    attempted_at: datetime

    model_config = ConfigDict(from_attributes=True)


# One answer inside a detailed history record
class HistoryAnswerResponse(BaseModel):

    question_id: int
    question_text: str
    topic: str
    selected_option: str
    correct_option: str
    is_correct: bool
    explanation: str


# Detailed information about one quiz attempt
class QuizHistoryDetailResponse(BaseModel):

    attempt_id: int
    total_questions: int
    score: int
    percentage: float
    attempted_at: datetime

    answers: list[HistoryAnswerResponse]
