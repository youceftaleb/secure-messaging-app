/**
 * Main application logic and coordination
 */

// API Configuration
const API_BASE = 'http://localhost:8000/api';
const WS_BASE = 'ws://localhost:8000/ws';

// Application state
const state = {
    username: null,
    encryptionConfig: null,
    ws: null,
    publicKeys: {},
    connectedUsers: [],
    pendingFaceRegistration: false
};

// Screen management
function showScreen(screenId) {
    document.querySelectorAll('.screen').forEach(screen => {
        screen.classList.remove('active');
    });
    document.getElementById(screenId).classList.add('active');
}

// Login function
async function login() {
    const username = document.getElementById('username').value.trim();
    const password = document.getElementById('password').value;

    if (!username || !password) {
        alert('Please enter username and password');
        return;
    }

    try {
        const response = await fetch(`${API_BASE}/auth/login`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ username, password })
        });

        const data = await response.json();

        if (response.ok) {
            state.username = username;
            showScreen('config-screen');
            updateKeyInput();
        } else {
            alert(data.detail || 'Login failed');
        }
    } catch (error) {
        console.error('Login error:', error);
        alert('Connection error. Is the server running?');
    }
}

// Show register screen (simplified)
function showRegister() {
    showScreen('register-screen');
}

// Show login screen
function showLogin() {
    showScreen('login-screen');
}

// Show face login screen
function showFaceLogin() {
    showScreen('face-login-screen');
    setTimeout(() => {
        startFaceLoginCamera(); 
    }, 100);
}

// Back to login from face login
function backToLogin() {
    stopFaceLoginCamera();
    showScreen('login-screen');
}

// Toggle registration fields based on type
function toggleRegistrationFields() {
    const regType = document.querySelector('input[name="reg-type"]:checked').value;
    const passwordFields = document.getElementById('password-fields');

    if (regType === 'face') {
        passwordFields.style.display = 'none';
    } else {
        passwordFields.style.display = 'block';
    }
}

// Register function
async function register() {
    const username = document.getElementById('reg-username').value.trim();
    const regType = document.querySelector('input[name="reg-type"]:checked').value;

    if (!username) {
        alert('Please enter username');
        return;
    }

    let password = null;
    let faceOnly = false;

    if (regType === 'password') {
        password = document.getElementById('reg-password').value;
        const passwordConfirm = document.getElementById('reg-password-confirm').value;

        if (!password) {
            alert('Please enter password');
            return;
        }

        if (password !== passwordConfirm) {
            alert('Passwords do not match!');
            return;
        }

        if (password.length < 4) {
            alert('Password must be at least 4 characters');
            return;
        }
    } else {
        // Face-only registration
        faceOnly = true;
    }

    try {
        const response = await fetch(`${API_BASE}/auth/register`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                username,
                password,
                face_only: faceOnly
            })
        });

        const data = await response.json();

        if (response.ok) {
            if (faceOnly) {
                // Must register face now
                alert('✅ Account created! Now you must register your face.');
                state.username = username;
                state.pendingFaceRegistration = true;
                showScreen('face-screen');
                setTimeout(() => {
                    startCamera();
                }, 100);
            } else {
                alert('✅ Registration successful! Please login.');
                showLogin();
                document.getElementById('username').value = username;
            }
        } else {
            alert('❌ ' + (data.detail || 'Registration failed'));
        }
    } catch (error) {
        console.error('Register error:', error);
        alert('❌ Connection error. Is the server running?');
    }
}

// Update key input based on encryption type
function updateKeyInput() {
    const type = document.getElementById('encryption-type').value;
    const keyConfig = document.getElementById('key-config');

    if (type === 'caesar') {
        keyConfig.innerHTML = `
            <div class="form-group">
                <label>Shift Key (1-25):</label>
                <input type="number" id="caesar-key" value="3" min="1" max="25" />
            </div>
        `;
    } else if (type === 'vigenere') {
        keyConfig.innerHTML = `
            <div class="form-group">
                <label>Keyword:</label>
                <input type="text" id="vigenere-key" placeholder="Enter keyword" value="SECRET" />
            </div>
        `;
    } else if (type === 'substitution') {
        keyConfig.innerHTML = `
            <div class="form-group">
                <label>Substitution Key (26 letters):</label>
                <input type="text" id="substitution-key" 
                       placeholder="QWERTYUIOPASDFGHJKLZXCVBNM"
                       maxlength="26"
                       style="text-transform: uppercase;" />
            </div>
            <button type="button" class="btn btn-secondary" onclick="generateSubstitutionKey()" style="width: auto; margin-top: 10px;">
                🎲 Generate Random Key
            </button>
            <div class="info" style="margin-top: 15px;">
                <p>💡 Key must be exactly 26 unique letters</p>
            </div>
        `;
    } else if (type === 'transposition') {
        keyConfig.innerHTML = `
            <div class="form-group">
                <label>Number of Columns (2-20):</label>
                <input type="number" id="transposition-key" value="5" min="2" max="20" />
            </div>
            <div class="info" style="margin-top: 15px;">
                <p>💡 Higher numbers = more scrambling</p>
            </div>
        `;
    } else if (type === 'rsa') {
        keyConfig.innerHTML = `
            <div class="info">
                <p>🔐 RSA keys will be generated automatically</p>
            </div>
        `;
    }
}

// Start chat with encryption configured
async function startChat() {
    const type = document.getElementById('encryption-type').value;
    let config = { type };

    console.log('Starting chat with type:', type);

    // Build config based on type
    if (type === 'caesar') {
        config.key = parseInt(document.getElementById('caesar-key').value);
    } else if (type === 'vigenere') {
        config.key = document.getElementById('vigenere-key').value;
        if (!config.key) {
            alert('Please enter a keyword');
            return;
        }
    } else if (type === 'substitution') {
        const keyInput = document.getElementById('substitution-key');
        if (!keyInput) {
            alert('Key input not found. Please try again.');
            return;
        }
        config.key = keyInput.value.toUpperCase().trim();
        console.log('Substitution key:', config.key);

        if (!config.key) {
            alert('Please enter a substitution key or click "Generate Random Key"');
            return;
        }
        if (config.key.length !== 26) {
            alert(`Substitution key must be exactly 26 letters (you entered ${config.key.length})`);
            return;
        }
        // Check for unique letters
        const uniqueLetters = new Set(config.key.split(''));
        if (uniqueLetters.size !== 26) {
            alert('Substitution key must contain 26 unique letters!');
            return;
        }
        if (!/^[A-Z]+$/.test(config.key)) {
            alert('Substitution key must contain only letters!');
            return;
        }
    } else if (type === 'transposition') {
        const keyInput = document.getElementById('transposition-key');
        if (!keyInput) {
            alert('Key input not found. Please try again.');
            return;
        }
        config.key = parseInt(keyInput.value);
        console.log('Transposition key:', config.key);

        if (!config.key || config.key < 2 || config.key > 20) {
            alert('Please enter a valid number of columns (2-20)');
            return;
        }
    } else if (type === 'rsa') {
        // Generate RSA keys
        try {
            const response = await fetch(`${API_BASE}/encryption/generate-rsa-keys`, {
                method: 'POST'
            });
            const keys = await response.json();
            config.public_key = [keys.public_key.e, keys.public_key.n];
            config.private_key = [keys.private_key.d, keys.private_key.n];
        } catch (error) {
            alert('Failed to generate RSA keys: ' + error.message);
            return;
        }
    }

    state.encryptionConfig = config;
    console.log('Encryption config set:', state.encryptionConfig);

    // Update UI
    document.getElementById('current-user').textContent = state.username;
    document.getElementById('encryption-badge').textContent = `🔐 ${type.toUpperCase()}`;

    // Connect to WebSocket
    connectWebSocket();

    showScreen('chat-screen');
}

// Generate random substitution key
async function generateSubstitutionKey() {
    try {
        console.log('Generating substitution key...');
        const response = await fetch(`${API_BASE}/encryption/generate-substitution-key`);

        if (!response.ok) {
            throw new Error('Failed to generate key');
        }

        const data = await response.json();
        console.log('Generated key:', data.key);

        const keyInput = document.getElementById('substitution-key');
        if (keyInput) {
            keyInput.value = data.key;
            console.log('Key set in input field');
        } else {
            console.error('substitution-key input not found');
            alert('Could not find key input field');
        }
    } catch (error) {
        console.error('Generate key error:', error);
        alert('Failed to generate key: ' + error.message);
    }
}

// Face registration functions
function showFaceRegistration() {
    console.log('Showing face registration screen');
    showScreen('face-screen');
    setTimeout(() => {
        startCamera();
    }, 100);
}

function skipFaceRegistration() {
    console.log('Skipping face registration');
    stopCamera();
    startChat();
}

function backToConfig() {
    console.log('Going back to config');
    stopCamera();
    showScreen('config-screen');
}

let videoStream = null;

async function startCamera() {
    try {
        console.log('Starting camera...');
        const video = document.getElementById('face-video');

        if (!video) {
            console.error('Video element not found');
            alert('Video element not found');
            return;
        }

        videoStream = await navigator.mediaDevices.getUserMedia({
            video: {
                width: { ideal: 640 },
                height: { ideal: 480 }
            }
        });

        video.srcObject = videoStream;
        await video.play();
        console.log('Camera started successfully');

    } catch (error) {
        console.error('Camera error:', error);

        if (error.name === 'NotAllowedError') {
            alert('❌ Camera access denied. Please allow camera access in your browser settings.');
        } else if (error.name === 'NotFoundError') {
            alert('❌ No camera found. Please connect a camera and try again.');
        } else {
            alert('❌ Could not access camera: ' + error.message);
        }
    }
}

function stopCamera() {
    console.log('Stopping camera...');
    if (videoStream) {
        videoStream.getTracks().forEach(track => {
            track.stop();
            console.log('Track stopped:', track.kind);
        });
        videoStream = null;
    }

    const video = document.getElementById('face-video');
    if (video) {
        video.srcObject = null;
    }
}

async function captureFace() {
    console.log('Capturing face...');

    const video = document.getElementById('face-video');
    const canvas = document.getElementById('face-canvas');

    if (!video || !canvas) {
        alert('Video or canvas element not found');
        return;
    }

    if (!video.videoWidth || !video.videoHeight) {
        alert('⚠️ Camera not ready. Please wait a moment and try again.');
        return;
    }

    const ctx = canvas.getContext('2d');

    // Set canvas size to match video
    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;

    // Draw current video frame to canvas
    ctx.drawImage(video, 0, 0, canvas.width, canvas.height);

    // Convert canvas to base64
    const imageData = canvas.toDataURL('image/jpeg', 0.8);

    console.log('Image captured, size:', imageData.length, 'bytes');

    // Show status
    showFaceStatus('⏳ Registering face...', 'info');

    try {
        const response = await fetch(`${API_BASE}/auth/register-face`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                username: state.username,
                image_data: imageData
            })
        });

        const data = await response.json();
        console.log('Registration response:', data);

        if (response.ok) {
            showFaceStatus('✅ ' + data.message, 'success');

            // Check if this was during face-only registration
            if (state.pendingFaceRegistration) {
                setTimeout(() => {
                    stopCamera();
                    state.pendingFaceRegistration = false;
                    alert('🎉 Face-only account setup complete! You can now login with your face.');
                    showLogin();
                }, 2000);
            } else {
                // Optional face registration during normal flow
                setTimeout(() => {
                    stopCamera();
                    startChat();
                }, 2000);
            }
        } else {
            showFaceStatus('❌ ' + (data.detail || 'Registration failed'), 'error');
        }
    } catch (error) {
        console.error('Face registration error:', error);
        showFaceStatus('❌ Connection error: ' + error.message, 'error');
    }
}

function showFaceStatus(message, type) {
    console.log('Face status:', type, message);

    const statusDiv = document.getElementById('face-status');
    const statusText = document.getElementById('face-status-text');

    if (!statusDiv || !statusText) {
        console.error('Status elements not found');
        return;
    }

    statusDiv.style.display = 'block';
    statusText.textContent = message;

    // Remove previous type classes
    statusDiv.classList.remove('success', 'error', 'info');

    // Add appropriate styling
    if (type === 'success') {
        statusDiv.classList.add('success');
        statusDiv.style.borderLeftColor = '#4CAF50';
    } else if (type === 'error') {
        statusDiv.classList.add('error');
        statusDiv.style.borderLeftColor = '#f44336';
    } else {
        statusDiv.classList.add('info');
        statusDiv.style.borderLeftColor = '#667eea';
    }
}


// Face login camera management
let faceLoginVideoStream = null;

async function startFaceLoginCamera() {
    try {
        const video = document.getElementById('face-login-video');

        faceLoginVideoStream = await navigator.mediaDevices.getUserMedia({
            video: { width: { ideal: 640 }, height: { ideal: 480 } }
        });

        video.srcObject = faceLoginVideoStream;
        await video.play();
    } catch (error) {
        console.error('Face login camera error:', error);
        alert('❌ Could not access camera: ' + error.message);
    }
}

function stopFaceLoginCamera() {
    if (faceLoginVideoStream) {
        faceLoginVideoStream.getTracks().forEach(track => track.stop());
        faceLoginVideoStream = null;
    }

    const video = document.getElementById('face-login-video');
    if (video) {
        video.srcObject = null;
    }
}

async function verifyFaceLogin() {
    const username = document.getElementById('face-login-username').value.trim();

    if (!username) {
        alert('Please enter your username');
        return;
    }

    const video = document.getElementById('face-login-video');
    const canvas = document.getElementById('face-login-canvas');

    if (!video.videoWidth || !video.videoHeight) {
        alert('⚠️ Camera not ready. Please wait and try again.');
        return;
    }

    const ctx = canvas.getContext('2d');
    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;
    ctx.drawImage(video, 0, 0, canvas.width, canvas.height);

    const imageData = canvas.toDataURL('image/jpeg', 0.8);

    showFaceLoginStatus('⏳ Verifying face...', 'info');

    try {
        const response = await fetch(`${API_BASE}/auth/login-face`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ username, image_data: imageData })
        });

        const data = await response.json();

        if (response.ok) {
            showFaceLoginStatus('✅ Face verified!', 'success');
            state.username = username;

            setTimeout(() => {
                stopFaceLoginCamera();
                showScreen('config-screen');
                updateKeyInput();
            }, 1500);
        } else {
            showFaceLoginStatus('❌ ' + (data.detail || 'Face verification failed'), 'error');
        }
    } catch (error) {
        console.error('Face login error:', error);
        showFaceLoginStatus('❌ Connection error', 'error');
    }
}

function showFaceLoginStatus(message, type) {
    const statusDiv = document.getElementById('face-login-status');
    const statusText = document.getElementById('face-login-status-text');

    statusDiv.style.display = 'block';
    statusText.textContent = message;

    statusDiv.classList.remove('success', 'error', 'info');

    if (type === 'success') {
        statusDiv.style.borderLeftColor = '#4CAF50';
    } else if (type === 'error') {
        statusDiv.style.borderLeftColor = '#f44336';
    } else {
        statusDiv.style.borderLeftColor = '#667eea';
    }
}

// WebSocket connection
function connectWebSocket() {
    state.ws = new WebSocket(`${WS_BASE}/${state.username}`);

    state.ws.onopen = () => {
        console.log('WebSocket connected');

        // Register or send public key
        if (state.encryptionConfig.type === 'rsa') {
            state.ws.send(JSON.stringify({
                type: 'public_key',
                e: state.encryptionConfig.public_key[0],
                n: state.encryptionConfig.public_key[1]
            }));
        } else {
            state.ws.send(JSON.stringify({ type: 'register' }));
        }
    };

    state.ws.onmessage = (event) => {
        const data = JSON.parse(event.data);
        handleWebSocketMessage(data);
    };

    state.ws.onerror = (error) => {
        console.error('WebSocket error:', error);
    };

    state.ws.onclose = () => {
        console.log('WebSocket closed');
        addSystemMessage('Disconnected from server');
    };
}

// Handle incoming WebSocket messages
function handleWebSocketMessage(data) {
    switch (data.type) {
        case 'message':
            receiveMessage(data.sender, data.content);
            break;
        case 'public_key':
            state.publicKeys[data.username] = [data.e, data.n];
            addSystemMessage(`🔑 Received public key from ${data.username}`);
            break;
        case 'user_list':
            updateUserList(data.users);
            break;
        case 'system':
            addSystemMessage(data.message);
            break;
    }
}

// Update connected users list
function updateUserList(users) {
    state.connectedUsers = users;
    const select = document.getElementById('recipient');

    // Save current selection
    const currentSelection = select.value;

    // Clear and rebuild
    select.innerHTML = '<option value="ALL">🌐 All Users</option>';

    users.forEach(user => {
        if (user !== state.username) {
            const option = document.createElement('option');
            option.value = user;
            option.textContent = `👤 ${user}`;
            select.appendChild(option);
        }
    });

    // Restore selection if still valid
    if ([...select.options].some(opt => opt.value === currentSelection)) {
        select.value = currentSelection;
    }

    addSystemMessage(`👥 ${users.length} users connected`);
}

// Handle key press in message input
function handleKeyPress(event) {
    if (event.key === 'Enter') {
        sendMessage();
    }
}