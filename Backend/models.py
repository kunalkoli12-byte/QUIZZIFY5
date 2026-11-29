
from sqlalchemy import (
    String,
    Integer,
    Text,
    Boolean,
    DateTime,
    Float,
    ForeignKey,
    UniqueConstraint,
    func
)

from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base


# ==========================================
# 1. USER MODEL
# ==========================================

class User(Base):

    __tablename__ = "users"

    user_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        index=True,
        nullable=False
    )

    password_hash: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    created_at: Mapped[DateTime] = mapped_column(
        DateTime,
        server_default=func.now()
    )

    # One user can have multiple quiz attempts
    attempts: Mapped[list["QuizAttempt"]] = relationship(
        back_populates="user",
        cascade="all, delete-orphan"
    )


# ==========================================
# 2. QUESTION MODEL
# ==========================================

class Question(Base):

    __tablename__ = "questions"

    question_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    source_id: Mapped[str] = mapped_column(
        String(20),
        unique=True,
        nullable=False
    )

    difficulty: Mapped[str] = mapped_column(
        String(20),
        nullable=False
    )
    

    question_text: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    topic: Mapped[str] = mapped_column(
        String(20),
        nullable=False
    )

    option_a: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    option_b: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    option_c: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    option_d: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    correct_option: Mapped[str] = mapped_column(
        String(1),
        nullable=False
    )

    explanation: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    # One question can appear in many submitted answers
    answers: Mapped[list["AttemptAnswer"]] = relationship(
        back_populates="question"
    )


# ==========================================
# 3. QUIZ ATTEMPT MODEL
# ==========================================

class QuizAttempt(Base):

    __tablename__ = "quiz_attempts"

    attempt_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.user_id"),
        nullable=False,
        index=True
    )

    total_questions: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    score: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    percentage: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    attempted_at: Mapped[DateTime] = mapped_column(
        DateTime,
        server_default=func.now()
    )

    # Connect this attempt to its user
    user: Mapped["User"] = relationship(
        back_populates="attempts"
    )

    # One attempt can have multiple answers
    answers: Mapped[list["AttemptAnswer"]] = relationship(
        back_populates="attempt",
        cascade="all, delete-orphan"
    )


# ==========================================
# 4. ATTEMPT ANSWER MODEL
# ==========================================

class AttemptAnswer(Base):

    __tablename__ = "attempt_answers"

    answer_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    attempt_id: Mapped[int] = mapped_column(
        ForeignKey("quiz_attempts.attempt_id"),
        nullable=False,
        index=True
    )

    question_id: Mapped[int] = mapped_column(
        ForeignKey("questions.question_id"),
        nullable=False,
        index=True
    )

    selected_option: Mapped[str] = mapped_column(
        String(1),
        nullable=False
    )

    is_correct: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False
    )

    # Connect answer to its quiz attempt
    attempt: Mapped["QuizAttempt"] = relationship(
        back_populates="answers"
    )

    # Connect answer to the original question
    question: Mapped["Question"] = relationship(
        back_populates="answers"
    )

    # Prevent duplicate answers to the same question in one attempt
    __table_args__ = (
        UniqueConstraint(
            "attempt_id",
            "question_id",
            name="unique_question_per_attempt"
        ),
    )
