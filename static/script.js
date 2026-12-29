const chatForm = document.getElementById("chat-form");
const userInput = document.getElementById("user-input");
const chatBox = document.getElementById("chat-box");
const sendButton = chatForm.querySelector("button");

function addMessage(message, className) {
    const newMessage = document.createElement("div");

    newMessage.className = className;
    newMessage.textContent = message;

    chatBox.appendChild(newMessage);
    chatBox.scrollTop = chatBox.scrollHeight;

    return newMessage;
}

chatForm.addEventListener("submit", async function(event) {
    event.preventDefault();

    const question = userInput.value.trim();

    if (question === "") {
        return;
    }

    addMessage(question, "user-message");

    userInput.value = "";
    sendButton.disabled = true;

    const loading = addMessage(
        "Sedang mencari informasi...",
        "bot-message"
    );

    try {
        const response = await fetch("/api/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: question
            })
        });

        const data = await response.json();

        if (response.ok) {
            if (typeof data.answer !== "string" ||
                data.answer.trim() === "") {
                loading.textContent = "AI belum memberikan jawaban.";
            } else if (
                typeof marked !== "undefined" &&
                typeof DOMPurify !== "undefined"
            ) {
                loading.innerHTML = DOMPurify.sanitize(
                    marked.parse(data.answer)
                );
            } else {
                loading.textContent = data.answer;
            }
        } else {
            loading.textContent = data.error || "Terjadi kesalahan.";
        }

    } catch (error) {
        console.error(error);
        loading.textContent = "Terjadi kesalahan: " + error.message;
    } finally {
        sendButton.disabled = false;
        chatBox.scrollTop = chatBox.scrollHeight;
    }
});