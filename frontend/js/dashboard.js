
// =====================================
// 1. SELECT HTML ELEMENTS
// =====================================

const welcomeMessage = document.getElementById("welcomeMessage");
const logoutBtn = document.getElementById("logoutBtn");

const startButtons = document.querySelectorAll(".start-btn");


// =====================================
// 2. CHECK USER AUTHENTICATION
// =====================================

async function loadDashboard() {

    try {

        const user = await apiRequest("/auth/me");

        // Display the logged-in user's name
        welcomeMessage.textContent = `Welcome, ${user.name}!`;

    } catch (error) {

        // If user is not logged in, redirect to login
        if (error.message === "Not authenticated") {
            window.location.href = "login.html";
            return;
        }

        welcomeMessage.textContent = "Unable to load your profile.";
        console.error("Dashboard error:", error);

    }

}


// =====================================
// 3. LOGOUT FUNCTIONALITY
// =====================================

logoutBtn.addEventListener("click", async function () {

    logoutBtn.disabled = true;
    logoutBtn.textContent = "Logging out...";

    try {

        await apiRequest("/auth/logout", {
            method: "POST"
        });

        window.location.href = "login.html";

    } catch (error) {

        console.error("Logout error:", error);

        logoutBtn.disabled = false;
        logoutBtn.textContent = "Logout";

        alert("Unable to log out. Please try again.");

    }

});


// =====================================
// 4. START QUIZ BUTTONS
// =====================================

startButtons.forEach(function (button) {

    button.addEventListener("click", function () {

        const selectedTopic = button.dataset.topic;

        window.location.href =
            `quiz.html?topic=${encodeURIComponent(selectedTopic)}`;

    });

});


// =====================================
// 5. LOAD DASHBOARD
// =====================================

loadDashboard();
