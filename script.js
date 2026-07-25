async function sendMessage() {
    const inputField = document.getElementById("user-input");
    const chatBox = document.getElementById("chat-box");
    const message = inputField.value.trim();

    if (!message) return;

    // Display user message
    const userDiv = document.createElement("div");
    userDiv.className = "message user-message";
    userDiv.textContent = message;
    chatBox.appendChild(userDiv);

    inputField.value = "";
    chatBox.scrollTop = chatBox.scrollHeight;

    // Display placeholder for AI reply
    const botDiv = document.createElement("div");
    botDiv.className = "message bot-message";
    botDiv.textContent = "Thinking...";
    chatBox.appendChild(botDiv);
    chatBox.scrollTop = chatBox.scrollHeight;

    try {
        const response = await fetch("https://healthcare-chatbot-w7wj.onrender.com/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ message: message })
        });

        const data = await response.json();

        if (response.ok) {
            botDiv.textContent = data.reply;
        } else {
            botDiv.textContent = "Error: " + (data.detail || "Unable to get response.");
        }
    } catch (err) {
        botDiv.textContent = "Error: Could not connect to backend server.";
        console.error("Fetch Error:", err);
    }

    chatBox.scrollTop = chatBox.scrollHeight;
}

function handleKeyPress(event) {
    if (event.key === "Enter") {
        sendMessage();
    }
}
