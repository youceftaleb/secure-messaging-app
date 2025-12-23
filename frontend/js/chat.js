/**
 * Chat messaging functionality
 */

// Send a message
async function sendMessage() {
    const input = document.getElementById('message-input');
    const message = input.value.trim();

    if (!message) return;

    const recipient = document.getElementById('recipient').value;

    try {
        // Encrypt the message
        let encrypted;
        if (state.encryptionConfig.type === 'rsa') {
            // For RSA, encrypt for each recipient
            if (recipient === 'ALL') {
                // Send to each user individually with their public key
                for (const user of state.connectedUsers) {
                    if (user !== state.username && state.publicKeys[user]) {
                        const userEncrypted = await encryptMessage(message, {
                            type: 'rsa',
                            public_key: state.publicKeys[user]
                        });

                        state.ws.send(JSON.stringify({
                            type: 'message',
                            recipient: user,
                            content: userEncrypted
                        }));
                    }
                }

                // Display in own chat
                displayMessage(state.username, message, recipient);
                input.value = '';
                return;
            } else {
                // Single recipient
                if (!state.publicKeys[recipient]) {
                    alert(`No public key for ${recipient}`);
                    return;
                }
                encrypted = await encryptMessage(message, {
                    type: 'rsa',
                    public_key: state.publicKeys[recipient]
                });
            }
        } else {
            // Symmetric encryption
            encrypted = await encryptMessage(message, state.encryptionConfig);
        }

        // Send through WebSocket
        state.ws.send(JSON.stringify({
            type: 'message',
            recipient: recipient,
            content: encrypted
        }));

        // Display in own chat
        displayMessage(state.username, message, recipient);

        // Clear input
        input.value = '';

    } catch (error) {
        console.error('Send error:', error);
        alert('Failed to send message');
    }
}

// Receive and decrypt message
async function receiveMessage(sender, encryptedContent) {
    try {
        // Decrypt the message
        const decrypted = await decryptMessage(encryptedContent, state.encryptionConfig);

        // Display
        displayMessage(sender, decrypted);

    } catch (error) {
        console.error('Receive error:', error);
        displayMessage(sender, '[Decryption failed]');
    }
}

// Display message in chat
function displayMessage(sender, content, recipient = null) {
    const messagesDiv = document.getElementById('chat-messages');
    const messageEl = document.createElement('div');
    messageEl.className = 'message';

    if (sender === state.username) {
        messageEl.classList.add('own-message');
        const recipientText = recipient && recipient !== 'ALL' ? ` → ${recipient}` : '';
        messageEl.innerHTML = `
            <div class="message-header">You${recipientText}</div>
            <div class="message-content">${escapeHtml(content)}</div>
        `;
    } else {
        messageEl.classList.add('other-message');
        messageEl.innerHTML = `
            <div class="message-header">${escapeHtml(sender)}</div>
            <div class="message-content">${escapeHtml(content)}</div>
        `;
    }

    messagesDiv.appendChild(messageEl);
    messagesDiv.scrollTop = messagesDiv.scrollHeight;
}

// Add system message
function addSystemMessage(message) {
    const messagesDiv = document.getElementById('chat-messages');
    const messageEl = document.createElement('div');
    messageEl.className = 'message system-message';
    messageEl.innerHTML = `<div class="message-content">${escapeHtml(message)}</div>`;

    messagesDiv.appendChild(messageEl);
    messagesDiv.scrollTop = messagesDiv.scrollHeight;
}

// Utility: Escape HTML
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}