from database import engine,Base
from models import User,Question,QuizAttempt,AttemptAnswer

Base.metadata.create_all(bind=engine)

print("All Quizzify tables created successfuly!!")