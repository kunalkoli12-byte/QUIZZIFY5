
from fastapi import Depends, Cookie, HTTPException, status
from sqlalchemy.orm import Session

from database import SessionLocal
from models import User
from security import verify_access_token


# Database session dependency
def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# Authentication dependency
def get_current_user(
    access_token: str | None = Cookie(default=None),
    db: Session = Depends(get_db)
):

    # Check whether the cookie exists
    if not access_token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Please log in first"
        )

    # Verify the JWT token
    user_id = verify_access_token(access_token)

    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token"
        )

    # Find the user in MySQL
    user = db.query(User).filter(
        User.user_id == user_id
    ).first()

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found"
        )

    return user
