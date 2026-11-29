
// 1. Select HTML elements
const historyList = document.getElementById("historyList");
const historyMessage = document.getElementById("historyMessage");
const dashboardBtn = document.getElementById("dashboardBtn");

// 2. Navigate back to dashboard
dashboardBtn.addEventListener("click", function () {
    window.location.href = "dashboard.html";
});

// 3. Format date and time
function formatDate(dateString) {
    const date = new Date(dateString);

    return date.toLocaleString("en-IN", {
        day: "2-digit",
        month: "short",
        year: "numeric",
        hour: "2-digit",
        minute: "2-digit"
    });
}

// 4. Fetch quiz history from backend
async function loadHistory() {
    historyMessage.textContent = "Loading your quiz history...";

    try {
        // Check whether the user is logged in
        await apiRequest("/auth/me");

        // Get all quiz attempts
        const history = await apiRequest("/quiz/history");

        historyMessage.textContent = "";

        // Check whether history is empty
        if (history.length === 0) {
            historyMessage.textContent = "You haven't attempted any quizzes yet.";
            return;
        }

        // Display each quiz attempt
        history.forEach(function (attempt) {

            // Create history card
            const card = document.createElement("div");
            card.classList.add("history-card");

            card.style.cursor = "pointer";

            card.addEventListener("click", function () {
                window.location.href = `attempt-review.html?id=${attempt.attempt_id}`;
            });

            // Attempt heading
            const heading = document.createElement("h3");
            heading.textContent = `Quiz Attempt #${attempt.attempt_id}`;

            // Score
            const score = document.createElement("p");
            score.textContent =
                `Score: ${attempt.score} / ${attempt.total_questions}`;

            // Percentage
            const percentage = document.createElement("p");
            percentage.textContent =
                `Percentage: ${attempt.percentage}%`;

            // Date and time
            const date = document.createElement("p");
            date.textContent =
                `Attempted on: ${formatDate(attempt.attempted_at)}`;

            // Add elements to card
            card.appendChild(heading);
            card.appendChild(score);
            card.appendChild(percentage);
            card.appendChild(date);

            // Add card to history list
            historyList.appendChild(card);
        });

    } catch (error) {
        console.error("History loading error:", error);

        if (error.message.toLowerCase().includes("log in")) {
            window.location.href = "login.html";
            return;
        }

        historyMessage.textContent = error.message;
    }
}

// 5. Load history when page opens
loadHistory();
