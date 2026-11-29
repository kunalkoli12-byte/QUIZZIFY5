
// =====================================
// 1. SELECT HTML ELEMENTS
// =====================================

const loginForm = document.getElementById("loginForm");
const emailInput = document.getElementById("email");
const passwordInput = document.getElementById("password");
const errorMessage = document.getElementById("errorMessage");

const submitButton = loginForm.querySelector(
    'button[type="submit"]'
);

// =====================================
// 2. SHOW / HIDE PASSWORD
// =====================================

const togglePassword = document.getElementById("togglePassword");

togglePassword.addEventListener("click", function () {

    if (passwordInput.type === "password") {
        passwordInput.type = "text";
        togglePassword.textContent = "Hide";
    } else {
        passwordInput.type = "password";
        togglePassword.textContent = "Show";
    }

});

// =====================================
// 3. LOGIN FORM SUBMISSION
// =====================================

loginForm.addEventListener("submit", async function (event) {

    event.preventDefault();

    errorMessage.textContent = "";
    errorMessage.style.color = "#f87171";

    const email = emailInput.value.trim();
    const password = passwordInput.value;

    submitButton.disabled = true;
    submitButton.textContent = "Logging in...";

    try {

        const data = await apiRequest("/auth/login", {
            method: "POST",

            body: JSON.stringify({
                email: email,
                password: password
            })
        });

        console.log("Login successful:", data);

        window.location.href = "dashboard.html";

    } catch (error) {

        errorMessage.textContent = error.message;

    } finally {

        submitButton.disabled = false;
        submitButton.textContent = "Login";

    }

});
