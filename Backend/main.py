
from fastapi.middleware.cors import CORSMiddleware


from fastapi import FastAPI

from routers import auth, questions, quiz


app = FastAPI(
    title="Quizzify API",
    description="Backend API for Quizzify Quiz Application",
    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



app.include_router(auth.router)

app.include_router(questions.router)

app.include_router(quiz.router)


@app.get("/")
def home():

    return {
        "message": "Welcome to Quizzify API"
    }
