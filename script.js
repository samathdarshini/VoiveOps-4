
// VoiceOps Saathi - Frontend JavaScript


// Change between pages
function showPage(pageId) {

    let pages = document.querySelectorAll(".page");

    pages.forEach(function(page) {
        page.classList.remove("active");
    });

    document.getElementById(pageId).classList.add("active");
}


// Send message to Gemini AI
async function sendMessage() {

    let input = document.getElementById("user-input");

    let message = input.value.trim();

    if (message === "") {
        return;
    }

    let chatBox = document.getElementById("chat-box");

    // Display user message
    let userMessage = document.createElement("div");

    userMessage.className = "user-message";
    userMessage.textContent = message;

    chatBox.appendChild(userMessage);

    input.value = "";

    // Display loading message
    let botMessage = document.createElement("div");

    botMessage.className = "bot-message";
    botMessage.textContent = "VoiceOps Saathi is thinking...";

    chatBox.appendChild(botMessage);

    chatBox.scrollTop = chatBox.scrollHeight;

    // Disable send button while waiting
    let sendButton = document.getElementById("send-button");

    sendButton.disabled = true;

    try {

        // Connect with Python backend
        let response = await fetch("/chat", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                message: message
            })

        });

        if (!response.ok) {
            throw new Error("Server connection failed");
        }

        let data = await response.json();

        // Display AI response
        botMessage.textContent = data.reply || "No response received.";

    } catch (error) {

        botMessage.textContent =
            "Sorry! Connection problem. Please try again.";

        console.log("Error:", error);

    } finally {

        sendButton.disabled = false;

        chatBox.scrollTop = chatBox.scrollHeight;

    }
}


// Enter key support
document.getElementById("user-input").addEventListener(
    "keydown",
    function(event) {

        if (event.key === "Enter") {
            sendMessage();
        }

    }
);


// Telugu voice input
function startVoice() {

    let SpeechRecognition =
        window.SpeechRecognition ||
        window.webkitSpeechRecognition;

    if (!SpeechRecognition) {

        alert("Voice recognition is not supported in this browser.");

        return;
    }

    let recognition = new SpeechRecognition();

    recognition.lang = "te-IN";

    recognition.continuous = false;

    recognition.interimResults = false;

    recognition.onstart = function() {

        document.getElementById("voice-button").textContent =
            "Listening...";

    };

    recognition.onresult = function(event) {

        let voiceText = event.results[0][0].transcript;

        document.getElementById("user-input").value = voiceText;

    };

    recognition.onerror = function(event) {

        alert("Voice input error: " + event.error);

    };

    recognition.onend = function() {

        document.getElementById("voice-button").textContent = "🎤";

    };

    recognition.start();
}


// Create maintenance ticket
async function createTicket() {

    let machineId = document.getElementById("machine-id").value.trim();

    let problem = document.getElementById("problem").value.trim();

    let result = document.getElementById("ticket-result");

    if (machineId === "" || problem === "") {

        result.textContent = "Please enter all details.";

        return;
    }

    result.textContent = "Creating maintenance ticket...";

    try {

        let response = await fetch("/tickets", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                machine_id: machineId,
                problem: problem
            })

        });

        let data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Ticket creation failed");
        }

        result.textContent =
            "Ticket created successfully! Ticket ID: " +
            data.ticket_id;

        document.getElementById("machine-id").value = "";

        document.getElementById("problem").value = "";

    } catch (error) {

        result.textContent =
            "Unable to create ticket: " + error.message;

    }
}
