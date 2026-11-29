
import json

from pathlib import Path

from database import SessionLocal
from models import Question


# Locate questions.json in the backend folder
file_path = Path(__file__).parent / "questions.json"


# Open and read the JSON file
with open(file_path, "r", encoding="utf-8") as file:
    questions_data = json.load(file)


# Create a database session
db = SessionLocal()

added_count = 0
skipped_count = 0

try:

    # Get IDs of questions already present in MySQL
    existing_ids = {
        row[0] for row in db.query(Question.source_id).all()
    }

    for item in questions_data:

        # Skip questions that have already been imported
        if item["id"] in existing_ids:
            skipped_count += 1
            continue

        # Convert the options list into a dictionary
        options = {
            option["id"]: option["text"]
            for option in item["options"]
        }

        # Create a SQLAlchemy Question object
        question = Question(
            source_id=item["id"],
            difficulty=item["difficulty"],
            topic=item["topic"],
            question_text=item["question"],
            option_a=options["A"],
            option_b=options["B"],
            option_c=options["C"],
            option_d=options["D"],
            correct_option=item["correctAnswer"],
            explanation=item["explanation"]
        )

        # Add question to the database session
        db.add(question)

        added_count += 1

    # Save all new questions in MySQL
    db.commit()

    print("Question import completed!")
    print("New questions added:", added_count)
    print("Existing questions skipped:", skipped_count)

except Exception as error:

    db.rollback()

    print("Import failed!")
    print(error)

finally:

    db.close()
