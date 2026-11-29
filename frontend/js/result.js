
// 1. Get the result from sessionStorage
const storedResult = sessionStorage.getItem("quizResult");

// 2. Check whether result data exists
if (!storedResult) {
    window.location.href = "dashboard.html";
}

// 3. Convert JSON string into JavaScript object
const result = JSON.parse(storedResult);

// 4. Calculate correct and incorrect answers
const correctAnswers = result.score;
const incorrectAnswers = result.total_questions - correctAnswers;

// 5. Select HTML elements
const percentageElement = document.getElementById("percentage");
const scoreText = document.getElementById("scoreText");
const performanceMessage = document.getElementById("performanceMessage");

const totalQuestionsElement = document.getElementById("totalQuestions");
const correctAnswersElement = document.getElementById("correctAnswers");
const incorrectAnswersElement = document.getElementById("incorrectAnswers");

const answersContainer = document.getElementById("answersContainer");

// 6. Display score summary
percentageElement.textContent = `${result.percentage}%`;

scoreText.textContent =
    `${result.score} / ${result.total_questions} Correct`;

totalQuestionsElement.textContent = result.total_questions;
correctAnswersElement.textContent = correctAnswers;
incorrectAnswersElement.textContent = incorrectAnswers;

// 7. Display performance message
if (result.percentage >= 80) {
    performanceMessage.textContent = "Excellent work! Keep it up.";
} else if (result.percentage >= 50) {
    performanceMessage.textContent = "Good effort! Keep practising.";
} else {
    performanceMessage.textContent = "Keep learning. You can improve!";
}

// 8. Display answer review
result.answers.forEach(function (answer, index) {

    const answerCard = document.createElement("div");
    answerCard.classList.add("answer-card");

    const questionHeading = document.createElement("h3");
    questionHeading.textContent = `Question ${index + 1}`;

    const selectedAnswer = document.createElement("p");
    selectedAnswer.textContent =
        `Your Answer: ${answer.selected_option || "Not answered"}`;

    const correctAnswer = document.createElement("p");
    correctAnswer.textContent =
        `Correct Answer: ${answer.correct_option}`;

    const explanation = document.createElement("p");
    explanation.textContent = `Explanation: ${answer.explanation}`;

    const status = document.createElement("p");
    status.textContent = answer.is_correct ? "Correct" : "Incorrect";
    status.classList.add(
        answer.is_correct ? "correct-status" : "incorrect-status"
    );

    answerCard.appendChild(questionHeading);
    answerCard.appendChild(selectedAnswer);
    answerCard.appendChild(correctAnswer);
    answerCard.appendChild(explanation);
    answerCard.appendChild(status);

    answersContainer.appendChild(answerCard);
});

// 9. Navigation buttons
document.getElementById("dashboardBtn").addEventListener("click", function () {
    window.location.href = "dashboard.html";
});

document.getElementById("historyBtn").addEventListener("click", function () {
    window.location.href = "history.html";
});
