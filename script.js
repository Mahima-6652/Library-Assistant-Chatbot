
function addMessage(text, className) {
    const box = document.getElementById("chat-box");
    const msg = document.createElement("div");
    msg.className = "message " + className;
    msg.innerText = text;
    box.appendChild(msg);
    box.scrollTop = box.scrollHeight;
}

function sendMessage() {
    const input = document.getElementById("user-input");
    const message = input.value.trim();
    if (!message) return;

    addMessage(message, "user");

    fetch("/chat", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({message})
    })
    .then(res => res.json())
    .then(data => addMessage(data.response, "bot"));

    input.value = "";
}
