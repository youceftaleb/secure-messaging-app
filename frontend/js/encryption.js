/**
 * Client-side encryption/decryption helpers
 * These call the backend API to perform encryption
 */

// Encrypt a message
async function encryptMessage(message, config) {
    try {
        const response = await fetch(`${API_BASE}/encryption/encrypt`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                message: message,
                config: config
            })
        });

        if (!response.ok) {
            throw new Error('Encryption failed');
        }

        const data = await response.json();
        return data.ciphertext;

    } catch (error) {
        console.error('Encryption error:', error);
        throw error;
    }
}

// Decrypt a message
async function decryptMessage(ciphertext, config) {
    try {
        const response = await fetch(`${API_BASE}/encryption/decrypt`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                ciphertext: ciphertext,
                config: config
            })
        });

        if (!response.ok) {
            throw new Error('Decryption failed');
        }

        const data = await response.json();
        return data.plaintext;

    } catch (error) {
        console.error('Decryption error:', error);
        throw error;
    }
}``