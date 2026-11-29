
// =====================================
// 1. SELECT HTML ELEMENTS
// =====================================

const quizTitle = document.getElementById("quizTitle");
const questionCounter = document.getElementById("questionCounter");
const progressPercentage = document.getElementById("progressPercentage");
const progressFill = document.getElementById("progressFill");
const questionText = document.getElementById("questionText");
const optionsContainer = document.getElementById("optionsContainer");
const nextBtn = document.getElementById("nextBtn");
const quizError = document.getElementById("quizError");


// =====================================
// 2. GET SELECTED TOPIC FROM URL
// =====================================

const urlParams = new URLSearchParams(window.location.search);

const selectedTopic = urlParams.get("topic");

// Only allow HTML or CSS
if (!["HTML", "CSS"].includes(selectedTopic)) {
    window.location.href = "dashboard.html";
}

quizTitle.textContent = `${selectedTopic} Quiz`;


// =====================================
// 3. QUIZ VARIABLES
// =====================================

let questions = [];
let currentQuestionIndex = 0;

// Stores the user's selected answers
const userAnswers = {};


// =====================================
// 4. FETCH QUESTIONS FROM BACKEND
// =====================================

async function loadQuestions() {

    try {

        // Check whether user is logged in
        await apiRequest("/auth/me");

        // Request 10 random questions of selected topic
        questions = await apiRequest(
            `/questions/?topic=${selectedTopic}&limit=10`
        );

        if (!Array.isArray(questions) || questions.length === 0) {
            throw new Error("No questions available for this topic.");
        }

        displayQuestion();

    } catch (error) {

        if (error.message === "Not authenticated") {
            window.location.href = "login.html";
            return;
        }

        quizError.textContent = error.message;
        questionText.textContent = "Unable to load questions.";

        console.error("Question loading error:", error);

    }

}


// =====================================
// 5. DISPLAY CURRENT QUESTION
// =====================================

function displayQuestion() {

    const question = questions[currentQuestionIndex];

    // Display question text
    questionText.textContent = question.question_text;

    // Update question counter
    const questionNumber = currentQuestionIndex + 1;
    const totalQuestions = questions.length;

    questionCounter.textContent =
        `Question ${questionNumber} of ${totalQuestions}`;

    // Update progress percentage
    const progress = Math.round(
        (questionNumber / totalQuestions) * 100
    );

    progressPercentage.textContent = `${progress}%`;
    progressFill.style.width = `${progress}%`;

    // Clear previous options
    optionsContainer.innerHTML = "";

    // Reset error message
    quizError.textContent = "";

    // Disable next button until an option is selected
    nextBtn.disabled = true;

    // Generate four options dynamically
    const options = [
        { key: "A", text: question.option_a },
        { key: "B", text: question.option_b },
        { key: "C", text: question.option_c },
        { key: "D", text: question.option_d }
    ];

    options.forEach(function (option) {

        const button = document.createElement("button");

        button.type = "button";
        button.classList.add("option-btn");

        button.textContent =
            `${option.key}. ${option.text}`;

        button.addEventListener("click", function () {
            selectOption(button, option.key);
        });

        optionsContainer.appendChild(button);

    });

}


// =====================================
// 6. SELECT AN ANSWER
// =====================================

function selectOption(selectedButton, selectedOption) {

    // Remove selected class from all options
    const allOptions =
        document.querySelectorAll(".option-btn");

    allOptions.forEach(function (button) {
        button.classList.remove("selected");
    });

    // Highlight selected option
    selectedButton.classList.add("selected");

    // Store selected answer
    const question =
        questions[currentQuestionIndex];

    userAnswers[question.question_id] = selectedOption;

    // Enable next button
    nextBtn.disabled = false;

}


// =====================================
// 7. NEXT QUESTION
// =====================================

nextBtn.addEventListener("click", function () {

    if (currentQuestionIndex < questions.length - 1) {

        currentQuestionIndex++;

        displayQuestion();

    } else {

        submitQuiz();

    }

});


// =====================================
// 8. START QUIZ
// =====================================

loadQuestions();


// =====================================
// 9. SUBMIT QUIZ TO BACKEND
// =====================================

async function submitQuiz() {

    // Disable button to prevent multiple submissions
    nextBtn.disabled = true;
    nextBtn.textContent = "Submitting...";

    quizError.textContent = "";

    try {

        // Convert stored answers into the format
        // expected by the FastAPI endpoint

        const answers = questions.map(function (question) {

            return {
                question_id: question.question_id,
                selected_option: userAnswers[question.question_id]
            };

        });

        // Send answers to backend
        const result = await apiRequest("/quiz/submit", {

            method: "POST",

            body: JSON.stringify({
                answers: answers
            })

        });

        console.log("Quiz submitted successfully:", result);

        // Temporarily store result for the result page
        sessionStorage.setItem(
            "quizResult",
            JSON.stringify(result)
        );

        // Navigate to result page
        window.location.href = "result.html";

    } catch (error) {

        console.error("Quiz submission error:", error);

        quizError.textContent = error.message;

        // Allow retry if submission fails
        nextBtn.disabled = false;
        nextBtn.textContent = "Retry Submission";

    }

}
