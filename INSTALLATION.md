# 🚀 Installation Guide

Complete installation guide for the Secure Messaging App.

## 📋 Table of Contents

- [System Requirements](#system-requirements)
- [Quick Installation](#quick-installation)
- [Detailed Installation](#detailed-installation)
- [Running the Application](#running-the-application)
- [Verification](#verification)
- [Troubleshooting](#troubleshooting)

---

## 💻 System Requirements

### Minimum Requirements

- **Operating System:** Windows 10+, macOS 10.14+, or Linux (Ubuntu 18.04+, Fedora 30+)
- **Python:** 3.8 or higher
- **RAM:** 2GB minimum (4GB recommended)
- **Disk Space:** 500MB for dependencies
- **Browser:** Chrome 90+, Firefox 88+, Edge 90+, Safari 14+

### Optional Requirements

- **Webcam:** For face authentication (built-in or USB)
- **Internet:** For initial package downloads (not required after installation)

---

## ⚡ Quick Installation

For experienced users who want to get started immediately:

```bash
# Clone repository
git clone https://github.com/youcef_taleb/secure-messaging-app.git
cd secure-messaging-app

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install basic dependencies (no face recognition)
pip install -r requirements.txt

# Start server
cd backend
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Open frontend/index.html in browser
```

---

## 📖 Detailed Installation

### Step 1: Download the Project

**Option A: Using Git (Recommended)**
```bash
git clone https://github.com/youcef_taleb/secure-messaging-app.git
cd secure-messaging-app
```

**Option B: Download ZIP**
1. Go to GitHub repository
2. Click "Code" → "Download ZIP"
3. Extract ZIP file
4. Open terminal/command prompt in extracted folder

### Step 2: Create Virtual Environment

A virtual environment keeps project dependencies isolated.

```bash
# Create virtual environment
python -m venv venv

# If 'python' doesn't work, try:
python3 -m venv venv
```

You should now see a `venv` folder in your project directory.

### Step 3: Activate Virtual Environment

**Windows (Command Prompt):**
```bash
venv\Scripts\activate
```

**Windows (PowerShell):**
```bash
venv\Scripts\Activate.ps1
```

If you get an error on PowerShell:
```bash
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
venv\Scripts\Activate.ps1
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

**Verification:**
Your prompt should now start with `(venv)`:
```
(venv) C:\Users\YourName\secure-messaging-app>
```

### Step 4: Install Dependencies

**Option A: Basic Installation (Recommended for beginners)**

Install without face recognition:

```bash
pip install fastapi==0.104.1
pip install uvicorn[standard]==0.24.0
pip install websockets==12.0
pip install pydantic==2.5.0
pip install python-multipart==0.0.6
pip install python-dotenv==1.0.0
pip install bcrypt==4.1.1
```

**Option B: Install from requirements.txt**

```bash
pip install -r requirements.txt # fastapi uvicorn[standard] websockets pydantic python-multipart python-dotenv bcrypt
```

**Option C: Full Installation (with face recognition)**

Only choose this if you want face authentication:

```bash
pip install -r requirements-full.txt
```

⚠️ **Note:** If face recognition installation fails, see [FACE_RECOGNITION_SETUP.md](FACE_RECOGNITION_SETUP.md)

### Step 5: Verify Installation

```bash
# Check FastAPI
python -c "import fastapi; print('FastAPI:', fastapi.__version__)"

# Check other dependencies
python -c "import uvicorn; print('Uvicorn installed')"
python -c "import websockets; print('WebSockets installed')"
python -c "import bcrypt; print('bcrypt installed')"
```

All commands should complete without errors.

---

## 🏃 Running the Application

### Start the Backend Server

```bash
# Make sure you're in the project root directory
cd backend

# Start the server
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

**Expected Output:**
```
INFO:     Will watch for changes in these directories: ['C:\\...\\backend']
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [12345] using WatchFiles
INFO:     Started server process [12346]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

**What the flags mean:**
- `--reload`: Auto-restart on code changes (development only)
- `--host 0.0.0.0`: Accept connections from any IP
- `--port 8000`: Run on port 8000

### Open the Frontend

**Option 1: Double-click (Easiest)**
- Navigate to the `frontend` folder
- Double-click `index.html`

**Option 2: Command Line**

**Windows:**
```bash
start frontend\index.html
```

**macOS:**
```bash
open frontend/index.html
```

**Linux:**
```bash
xdg-open frontend/index.html
```

**Option 3: Drag and Drop**
- Drag `frontend/index.html` into your browser

### Verify Everything Works

1. Frontend should open in browser
2. You should see the login page
3. Check browser console (F12) - no errors
4. Backend terminal should show connection messages

---

## ✅ Verification

### Test 1: Create an Account

1. Click "🆕 Create Account"
2. Enter username: `testuser`
3. Select "🔒 Password-based"
4. Enter password: `test1234`
5. Confirm password: `test1234`
6. Click "✅ Register"

**Success:** You should see "Registration successful!"

### Test 2: Configure Encryption

1. Select "Caesar Cipher"
2. Enter shift: `3`
3. Click "🚀 Start Chat"

**Success:** You should enter the chat interface