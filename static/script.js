function sendMessage() {
    const input = document.getElementById("userInput");
    const text = input.value.trim();

    if (!text) return;

    const chatBox = document.getElementById("chatBox");

    // Add user message
    chatBox.innerHTML += `
        <div class="message user">${text}</div>
    `;

    input.value = "";

    // Scroll to bottom
    chatBox.scrollTop = chatBox.scrollHeight;

    // Send to backend
    fetch("/predict", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ text: text })
    })
    .then(response => response.json())
    .then(data => {

        if (data.error) {
            chatBox.innerHTML += `
                <div class="message bot error">${data.error}</div>
            `;
            return;
        }

        const therapy = data.therapy;

        let stepsHTML = "";
        therapy.steps.forEach(step => {
            stepsHTML += `<li>${step}</li>`;
        });

        chatBox.innerHTML += `
            <div class="message bot">
                <strong>${therapy.title}</strong><br><br>
                ${therapy.validate}<br><br>
                ${therapy.explain}<br><br>
                <ul>${stepsHTML}</ul>
                <strong>${therapy.prompt}</strong>
            </div>
        `;

        chatBox.scrollTop = chatBox.scrollHeight;
    });
}
