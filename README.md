# 🔐 Secure Messaging App

A modern, web-based encrypted messaging application featuring multiple encryption algorithms and biometric authentication.

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104.1-green.svg)](https://fastapi.tiangolo.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## ✨ Features

### 🔒 Five Encryption Algorithms
- **Caesar Cipher** - Classic shift cipher
- **Vigenère Cipher** - Polyalphabetic substitution
- **Substitution Cipher** - Custom alphabet mapping with random key generation
- **Transposition Cipher** - Columnar transposition
- **RSA** - Asymmetric public-key cryptography

### 👤 Multiple Authentication Methods
- **Password-based** - Traditional username/password
- **Face Recognition** - Biometric authentication (optional)
- **Hybrid** - Use both methods for maximum flexibility

### 💬 Real-Time Messaging
- WebSocket-based instant communication
- Private and broadcast messages
- User presence tracking
- Online/offline status

### 🎨 Modern Web Interface
- Clean, responsive design
- No installation required
- Works in any modern browser
- Real-time updates

## 📸 Screenshots

<!-- Screenshot 1: Login Screen -->
![Login Screen](docs/images/login_screen.png)
*Multiple authentication options including password and face recognition*

<!-- Screenshot 2: Chat Interface -->
![Chat Interface](docs/images/chat_interface.png)
*Real-time encrypted messaging with multiple cipher support*

<!-- Screenshot 3: Encryption Configuration -->
![Encryption Config](docs/images/encryption_config.png)
*Choose from five different encryption algorithms*

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- Modern web browser (Chrome, Firefox, Edge, Safari)
- Webcam (optional, for face authentication)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/youcef_taleb/secure-messaging-app.git
cd secure-messaging-app
```

2. **Set up Python environment**
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

3. **Install dependencies**

**Basic installation (without face recognition):**
```bash
pip install -r requirements.txt
```

**Full installation (with face recognition):**
```bash
pip install -r requirements-full.txt
```

> **Note:** Face recognition is optional. See [FACE_RECOGNITION_SETUP.md](FACE_RECOGNITION_SETUP.md) for detailed installation instructions.

### Running the Application

1. **Start the backend server**
```bash
cd backend
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete.
```

2. **Open the frontend**

Simply open `frontend/index.html` in your web browser:
```bash
# On Windows
start frontend/index.html

# On macOS
open frontend/index.html

# On Linux
xdg-open frontend/index.html
```

3. **Access the application**

The app will be running at `http://localhost:8000` (backend) with the frontend opened in your browser.

## 📖 Usage

### Creating an Account

**Option 1: Password-Based Account**
1. Click "🆕 Create Account"
2. Enter username
3. Select "🔑 Password-based"
4. Enter and confirm password
5. Click "✅ Register"

**Option 2: Face-Only Account (Passwordless)**
1. Click "🆕 Create Account"
2. Enter username
3. Select "👤 Face-only"
4. Click "✅ Register"
5. Allow camera access and capture your face

### Logging In

**Password Login:**
1. Enter username and password
2. Click "🔓 Login with Password"

**Face Login:**
1. Click "👤 Login with Face"
2. Enter username
3. Allow camera access and verify your face

### Configuring Encryption

After login, select your preferred encryption method:

1. **Caesar Cipher**: Choose shift value (1-25)
2. **Vigenère Cipher**: Enter a keyword
3. **Substitution Cipher**: Generate or enter 26-letter key
4. **Transposition Cipher**: Set number of columns (2-20)
5. **RSA**: Keys generated automatically

Click "🚀 Start Chat" to enter the chat room.

### Sending Messages

- **Broadcast**: Select "All Users" to send to everyone
- **Private**: Select specific user to send private message
- Type message and press Enter or click "📤 Send"

## 🏗️ Project Structure

```
secure-messaging-app/
├── backend/                 # Python backend
│   ├── api/                # REST API and WebSocket endpoints
│   ├── auth/               # Authentication logic
│   ├── encryption/         # Encryption algorithms
│   ├── messaging/          # Message handling
│   ├── config.py           # Configuration
│   └── main.py             # FastAPI application
├── frontend/               # Web frontend
│   ├── css/               # Stylesheets
│   ├── js/                # JavaScript modules
│   └── index.html         # Main HTML page
├── docs/                   # Documentation
│   ├── images/            # Screenshots for README
│   └── user_manual.tex    # LaTeX user manual
├── data/                   # Application data (gitignored)
│   ├── faces/             # Face encodings
│   └── users_db.json      # User database
├── requirements.txt        # Basic Python dependencies
├── requirements-full.txt   # Full dependencies with face recognition
└── README.md              # This file
```

## 🔧 Configuration

### Backend Configuration

Edit `backend/config.py` to customize:
- Server host and port
- Data directory paths
- Security settings
- CORS origins

### Encryption Settings

Each algorithm can be configured:
- Caesar: Shift value (1-25)
- Vigenère: Keyword length and complexity
- Substitution: Random or custom 26-letter key
- Transposition: Column count (2-20)
- RSA: Key size (configured in code, 200-500 bit for educational purposes)

## 🔐 Security Notes

⚠️ **Important**: This application is designed for **educational purposes**. 

- Caesar, Vigenère, Substitution, and Transposition ciphers are **classical ciphers** and not secure for real-world sensitive data
- RSA implementation uses smaller key sizes suitable for learning
- Face recognition stores mathematical encodings, not photos
- Messages are not persisted after logout
- For production use, additional security measures are recommended

## 🧪 Testing

### Test Basic Functionality

1. **Register two accounts** (Alice and Bob)
2. **Login with both** in different browsers
3. **Select same encryption** (e.g., Caesar with key=3)
4. **Send messages** between users
5. **Verify encryption** works correctly

### Test Face Authentication

1. **Register face-only account**
2. **Capture face** in good lighting
3. **Logout and login** with face
4. **Verify recognition** works

### Test Different Algorithms

Try each encryption method:
- Caesar: Simple and fast
- Vigenère: More secure than Caesar
- Substitution: Use random key generator
- Transposition: Try different column counts
- RSA: Automatic key exchange

## 📚 Documentation

- **[INSTALLATION.md](INSTALLATION.md)** - Detailed installation guide
- **[USER_GUIDE.md](USER_GUIDE.md)** - Complete user guide
- **[FACE_RECOGNITION_SETUP.md](FACE_RECOGNITION_SETUP.md)** - Face recognition setup
- **[docs/user_manual.pdf](docs/user_manual.pdf)** - PDF user manual
- **[API Documentation](http://localhost:8000/docs)** - Interactive API docs (when server running)

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 🐛 Troubleshooting

### Backend won't start
```bash
# Check if port 8000 is in use
# Kill process using port 8000 or use different port
python -m uvicorn main:app --reload --port 8001
```

### Frontend not loading
- Make sure backend is running on port 8000
- Check browser console (F12) for errors
- Try hard refresh (Ctrl+Shift+R)

### Face recognition issues
- See [FACE_RECOGNITION_SETUP.md](FACE_RECOGNITION_SETUP.md)
- Face recognition is optional - skip if having issues
- Use password authentication instead

### Messages not encrypting
- Ensure both users use **same encryption algorithm**
- Ensure both users use **same key/settings**
- Check browser console for errors

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

**Youcef Taleb**
- GitHub: [@youcef_taleb](https://github.com/youcef_taleb)

## 🙏 Acknowledgments

- FastAPI for the excellent web framework
- face_recognition library for biometric authentication
- dlib for face detection
- OpenCV for computer vision capabilities

## 📧 Contact

For questions, issues, or suggestions:
- Open an issue on GitHub
- Check existing documentation
- Review troubleshooting guide

---

**⭐ If you find this project useful, please consider giving it a star!**