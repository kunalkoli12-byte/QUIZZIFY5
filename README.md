# Quizzify – Online Quiz Application

Quizzify is a web-based quiz application that allows users to register, log in, attempt quizzes, calculate their scores, and view their quiz history. It provides a simple and interactive platform for testing knowledge through quizzes.

## Features

- **User Authentication:** User registration, login, and logout functionality.
- **Secure Access:** Protected user profile and authenticated routes.
- **Quiz System:** Fetch and display quiz questions stored in a MySQL database.
- **Quiz Submission:** Submit answers and calculate scores automatically.
- **Score History:** View previous quiz results.
- **Database Integration:** Store user information, questions, and quiz records.

## Technologies Used

### Backend
- Python
- FastAPI
- Uvicorn
- SQLAlchemy
- Pydantic
- PyMySQL
- MySQL
- JWT Authentication
- Argon2 Password Hashing

### Frontend
- HTML
- CSS
- JavaScript

## Project Structure

```text
QUIZZIFY/
│
├── Backend/
│   ├── main.py
│   ├── venv/
│   ├── requirements.txt
│   └── .env
│
├── Frontend/
│   ├── HTML files
│   ├── CSS files
│   └── JavaScript files
│
└── README.md
```

*Note: The structure above is a simplified overview.*

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <YOUR_REPOSITORY_URL>
```

### 2. Navigate to the Backend Folder

```bash
cd QUIZZIFY/Backend
```

### 3. Create a Virtual Environment (if not already present)

```bash
python -m venv venv
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file inside the Backend folder and configure the required database credentials and application settings.

### 6. Start the Backend Server

**IMPORTANT: Follow these commands in the terminal in the given order whenever you want to start operating the backend.**

First, activate the virtual environment:

```powershell
.\venv\Scripts\Activate
```

After successful activation, start the FastAPI server:

```bash
uvicorn main:app --reload
```

The backend server will start locally. You can access the API documentation at:

```text
http://127.0.0.1:8000/docs
```

## Database

Quizzify uses MySQL to store application data, including user information, quiz questions, and quiz-related records.

Make sure MySQL is running and the database credentials in the `.env` file are correctly configured.

## Security Notes

- Do not upload your `.env` file to GitHub.
- Do not upload your `venv/` folder.
- Keep sensitive credentials and secret keys private.
- Use `.env.example` to share the required environment variable names without exposing actual values.

## Future Improvements

- Add more quiz categories and difficulty levels.
- Introduce a leaderboard system.
- Improve the user dashboard.
- Add more detailed performance analytics.

---

**Developed as a college project.**

