
// 1. Select HTML elements
const percentageElement = document.getElementById("percentage");
const scoreText = document.getElementById("scoreText");
const attemptDate = document.getElementById("attemptDate");

const totalQuestions = document.getElementById("totalQuestions");
const correctAnswers = document.getElementById("correctAnswers");
const incorrectAnswers = document.getElementById("incorrectAnswers");

const answersContainer = document.getElementById("answersContainer");
const reviewError = document.getElementById("reviewError");

// 2. Navigation buttons
document.getElementById("historyBtn").addEventListener("click", function () {
    window.location.href = "history.html";
});

document.getElementById("dashboardBtn").addEventListener("click", function () {
    window.location.href = "dashboard.html";
});

// 3. Format date
function formatDate(dateString) {
    return new Date(dateString).toLocaleString("en-IN", {
        day: "2-digit",
        month: "short",
        year: "numeric",
        hour: "2-digit",
        minute: "2-digit"
    });
}

// 4. Display attempt details
function displayAttempt(data) {
    percentageElement.textContent = `${data.percentage}%`;

    scoreText.textContent =
        `${data.score} / ${data.total_questions} Correct`;

    attemptDate.textContent =
        `Attempted on: ${formatDate(data.attempted_at)}`;

    totalQuestions.textContent = data.total_questions;
    correctAnswers.textContent = data.score;
    incorrectAnswers.textContent = data.total_questions - data.score;

    // Display individual answer reviews
    data.answers.forEach(function (answer, index) {
        const card = document.createElement("div");
        card.classList.add("answer-card");

        const question = document.createElement("h3");
        question.textContent =
            `Q${index + 1}. ${answer.question_text}`;

        const selected = document.createElement("p");
        selected.textContent =
            `Your answer: ${answer.selected_option}`;

        const correct = document.createElement("p");
        correct.textContent =
            `Correct answer: ${answer.correct_option}`;

        const status = document.createElement("p");
        status.textContent = answer.is_correct ? "Correct" : "Incorrect";
        status.classList.add(
            answer.is_correct ? "correct-answer" : "incorrect-answer"
        );

        const explanation = document.createElement("p");
        explanation.textContent =
            `Explanation: ${answer.explanation || "No explanation available."}`;

        card.appendChild(question);
        card.appendChild(selected);
        card.appendChild(correct);
        card.appendChild(status);
        card.appendChild(explanation);

        answersContainer.appendChild(card);
    });
}

// 5. Fetch selected attempt from backend
async function loadAttemptReview() {
    try {
        const params = new URLSearchParams(window.location.search);
        const attemptId = params.get("id");

        if (!attemptId || !/^\d+$/.test(attemptId)) {
            throw new Error("Invalid quiz attempt ID.");
        }

        const data = await apiRequest(`/quiz/history/${attemptId}`);

        displayAttempt(data);

    } catch (error) {
        console.error("Attempt review error:", error);

        if (error.message.toLowerCase().includes("log in")) {
            window.location.href = "login.html";
            return;
        }

        reviewError.textContent = error.message;
    }
}

// 6. Load attempt when page opens
loadAttemptReview();
