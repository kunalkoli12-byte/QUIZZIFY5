from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    Response,
    status
)

from sqlalchemy.orm import Session
from pwdlib import PasswordHash

from database import SessionLocal
from models import User
from schemas import UserCreate, UserResponse, LoginRequest
from security import create_access_token
from dependencies import get_db, get_current_user

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

password_hash = PasswordHash.recommended()




# User registration endpoint
@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)

def register_user(
    user_data: UserCreate,
    db: Session = Depends(get_db)
):

    # Check whether email already exists
    existing_user = db.query(User).filter(
        User.email == user_data.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email is already registered"
        )

    # Hash the password
    hashed_password = password_hash.hash(user_data.password)

    # Create a new SQLAlchemy user object
    new_user = User(
        name=user_data.name,
        email=user_data.email,
        password_hash=hashed_password
    )

    # Save user in MySQL
    db.add(new_user)
    db.commit()

    # Refresh to get generated database values
    db.refresh(new_user)

    return new_user


# User login endpoint
@router.post(
    "/login",
    response_model=UserResponse
)
def login_user(
    login_data: LoginRequest,
    response: Response,
    db: Session = Depends(get_db)
):

    # Find user using email
    user = db.query(User).filter(
        User.email == login_data.email
    ).first()

    # Check whether user exists and password is correct
    if not user or not password_hash.verify(
        login_data.password,
        user.password_hash
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    # Generate JWT token
    access_token = create_access_token(user.user_id)

    # Store token in HttpOnly cookie
    response.set_cookie(
        key="access_token",
        value=access_token,
        httponly=True,
        secure=False,
        samesite="lax",
        max_age=30 * 60
    )

    return user




# Get currently logged-in user
@router.get(
    "/me",
    response_model=UserResponse
)
def get_my_profile(
    current_user: User = Depends(get_current_user)
):

    return current_user



# User logout endpoint
@router.post("/logout")
def logout_user(response: Response):

    response.delete_cookie(
        key="access_token",
        httponly=True,
        secure=False,
        samesite="lax",
        path="/"
    )

    return {
        "message": "Successfully logged out"
    }
