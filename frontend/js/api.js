
// 1. Backend base URL

const API_BASE_URL = "http://127.0.0.1:8000";


// 2. Reusable API request function

async function apiRequest(endpoint, options = {}) {

    // Build the complete URL
    const url = `${API_BASE_URL}${endpoint}`;


    // Configure the request
    const config = {

        // Include authentication cookies
        credentials: "include",

        // Default request headers
        headers: {
            "Content-Type": "application/json",
            ...options.headers
        },

        // Include all other supplied options
        ...options

    };


    // Send the request to FastAPI
    const response = await fetch(url, config);


    // Read the response body
    const data = await response.json();


    // Handle unsuccessful responses
    if (!response.ok) {

        const message =
            typeof data.detail === "string"
                ? data.detail
                : "Something went wrong.";

        throw new Error(message);

    }


    // Return successful response data
    return data;

}




