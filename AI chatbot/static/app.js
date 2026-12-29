const form = document.getElementById('chat-form');
const input = document.getElementById('message-input');
const messages = document.getElementById('messages');
const send = document.getElementById('send-button');
const suggestions = document.getElementById('suggestions');
let history = [];

function addMessage(role, text, sources = []) {
    const article = document.createElement('article');
    article.className = `message ${role}`;
    const avatar = document.createElement('div');
    avatar.className = 'avatar';
    avatar.textContent = role === 'bot' ? 'R' : 'Y';
    const bubble = document.createElement('div');
    bubble.className = 'bubble';
    const paragraph = document.createElement('p');
    paragraph.textContent = text;
    bubble.appendChild(paragraph);
    const meta = document.createElement('span');
    meta.className = 'meta';
    meta.textContent = role === 'bot' ? 'RIBOT' : 'YOU';
    bubble.appendChild(meta);
    if (sources.length) {
        const source = document.createElement('div');
        source.className = 'sources';
        source.textContent = 'Knowledge references: ' + sources.join(', ');
        bubble.insertBefore(source, meta);
    }
    article.append(avatar, bubble);
    messages.appendChild(article);
    messages.scrollTop = messages.scrollHeight;
    return article;
}

async function sendMessage(text) {
    const clean = text.trim();
    if (!clean || send.disabled) return;
    addMessage('user', clean);
    input.value = '';
    input.style.height = 'auto';
    suggestions.hidden = true;
    send.disabled = true;

    const pending = addMessage('bot', 'Thinking…');
    const paragraph = pending.querySelector('p');
    paragraph.className = 'typing';
    let answer = '';

    try {
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({message: clean, history})
        });
        if (!response.ok) {
            let message = 'Something went wrong.';
            try {
                const data = await response.json();
                message = data.error || message;
            } catch (_) {}
            throw new Error(message);
        }
        if (!response.body) throw new Error('Streaming is not supported by this browser.');

        const reader = response.body.getReader();
        const decoder = new TextDecoder();
        let buffer = '';
        let completed = false;

        function handleEvent(block) {
            const line = block.split(/\r?\n/).find(item => item.startsWith('data: '));
            if (!line) return;
            const event = JSON.parse(line.slice(6));
            if (event.type === 'token') {
                answer += event.content;
                paragraph.className = '';
                paragraph.textContent = answer;
                messages.scrollTop = messages.scrollHeight;
            } else if (event.type === 'done') {
                completed = true;
                if (event.sources && event.sources.length) {
                    const source = document.createElement('div');
                    source.className = 'sources';
                    source.textContent = 'Knowledge references: ' + event.sources.join(', ');
                    pending.querySelector('.bubble').insertBefore(
                        source, pending.querySelector('.meta')
                    );
                }
                history.push(
                    {role: 'user', content: clean},
                    {role: 'assistant', content: answer}
                );
                history = history.slice(-8);
            } else if (event.type === 'error') {
                throw new Error(event.message || 'The AI response failed.');
            }
        }

        while (true) {
            const {value, done} = await reader.read();
            if (done) break;
            buffer += decoder.decode(value, {stream: true});
            const blocks = buffer.split(/\r?\n\r?\n/);
            buffer = blocks.pop();
            for (const block of blocks) handleEvent(block);
        }
        buffer += decoder.decode();
        if (buffer.trim()) handleEvent(buffer);
        if (!completed) throw new Error('The response ended unexpectedly. Please try again.');
        paragraph.className = '';
    } catch (error) {
        paragraph.className = '';
        paragraph.textContent = error.message;
    } finally {
        send.disabled = false;
        input.focus();
        messages.scrollTop = messages.scrollHeight;
    }
}

form.addEventListener('submit', event => {
    event.preventDefault();
    sendMessage(input.value);
});
input.addEventListener('input', () => {
    input.style.height = 'auto';
    input.style.height = Math.min(input.scrollHeight, 120) + 'px';
});
suggestions.addEventListener('click', event => {
    if (event.target.matches('button')) sendMessage(event.target.textContent);
});
