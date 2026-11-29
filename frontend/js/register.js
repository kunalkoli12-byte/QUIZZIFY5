
// =====================================
// 1. SELECT HTML ELEMENTS
// =====================================

const registerForm = document.getElementById("registerForm");

const nameInput = document.getElementById("name");

const emailInput = document.getElementById("email");

const passwordInput = document.getElementById("password");

const confirmPasswordInput =
    document.getElementById("confirmPassword");

const errorMessage = document.getElementById("errorMessage");

const submitButton = registerForm.querySelector(
    'button[type="submit"]'
);


// =====================================
// 2. SHOW / HIDE PASSWORD
// =====================================

const passwordToggleButtons =
    document.querySelectorAll(".password-toggle");

passwordToggleButtons.forEach(function (button) {

    button.addEventListener("click", function () {

        const targetId = button.dataset.target;

        const targetInput = document.getElementById(targetId);

        if (targetInput.type === "password") {

            targetInput.type = "text";
            button.textContent = "Hide";

        } else {

            targetInput.type = "password";
            button.textContent = "Show";

        }

    });

});


// =====================================
// 3. REGISTRATION FORM SUBMISSION
// =====================================

registerForm.addEventListener("submit", async function (event) {

    // Prevent normal form submission
    event.preventDefault();

    // Clear previous message
    errorMessage.textContent = "";
    errorMessage.style.color = "#f87171";


    // Read input values
    const name = nameInput.value.trim();

    const email = emailInput.value.trim();

    const password = passwordInput.value;

    const confirmPassword = confirmPasswordInput.value;


    // Check whether passwords match
    if (password !== confirmPassword) {

        errorMessage.textContent = "Passwords do not match.";

        return;

    }


    // Prevent multiple submissions
    submitButton.disabled = true;

    submitButton.textContent = "Creating account...";


    try {

        // Send registration request to FastAPI
        const data = await apiRequest("/auth/register", {

            method: "POST",

            body: JSON.stringify({

                name: name,

                email: email,

                password: password

            })

        });


        // Registration successful
        errorMessage.style.color = "#4ade80";

        errorMessage.textContent =
            `Account created successfully! Welcome, ${data.name}.`;


        // Redirect to login page
        setTimeout(function () {

            window.location.href = "login.html";

        }, 1500);


    } catch (error) {

        // Display backend or network error
        errorMessage.textContent = error.message;

    } finally {

        // Restore button if the user remains on this page
        submitButton.disabled = false;

        submitButton.textContent = "Create Account";

    }

});
