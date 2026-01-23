const chatWindow = document.getElementById('chat-window');

async function sendMessage() {
    const input = document.getElementById('user-input');
    const text = input.value.trim();

    if (!text) return;

    addMessage(text, 'user', 'assets/img/kuromi.jpg');
    input.value = '';

    try {
        const response = await fetch(CONFIG.API_URL, {
            method: 'POST',
            mode: 'cors',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                messages: [{ role: "user", content: text }]
            })
        });

        if (!response.ok) throw new Error("Erro na conexão");

        const data = await response.json();

        addMessage(data.reply, 'bot', 'assets/img/hellokitty.png');

    } catch (error) {
        console.error(error);
        addMessage("Puxa, meu lacinho deu um nó! 🎀💔 Tente novamente.", 'bot', 'assets/img/hellokitty.png');
    }
}

function addMessage(text, side, avatarPath) {
    const row = document.createElement('div');
    row.classList.add('message-row', side);

    const content = side === 'bot' ? marked.parse(text) : text;

    row.innerHTML = `
        <img src="${avatarPath}" class="avatar-img" onerror="this.src='https://via.placeholder.com/40'">
        <div class="bubble">${content}</div>
    `;

    chatWindow.appendChild(row);
    chatWindow.scrollTop = chatWindow.scrollHeight;
}

document.getElementById('user-input').addEventListener('keypress', (e) => {
    if (e.key === 'Enter') sendMessage();
});
