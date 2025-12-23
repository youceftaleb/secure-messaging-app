# 👤 Face Recognition Setup Guide

Complete guide to setting up face recognition for the Secure Messaging App.

## ⚠️ Important Notes

- Face recognition is **completely optional**
- The app works perfectly fine with just password authentication
- This feature requires additional dependencies that can be tricky to install
- If you encounter issues, you can skip face recognition and use passwords instead

---

## 📋 Prerequisites

### System Requirements

**Windows:**
- Visual Studio Build Tools 2019 or later
- CMake 3.12 or higher
- Windows 10 or later

**macOS:**
- Xcode Command Line Tools
- Homebrew (recommended)
- macOS 10.14 or later

**Linux:**
- GCC/G++ compiler
- CMake 3.12 or higher
- Python development headers

### Hardware Requirements

- Webcam (built-in or USB)
- Good lighting for face capture
- At least 2GB free RAM

---

## 🔧 Installation Instructions

### Option 1: Quick Install (Try This First)

```bash
# Make sure you're in your virtual environment
pip install -r requirements-full.txt
```

If this works without errors, **you're done!** Skip to [Testing Your Setup](#testing-your-setup).

If you get errors, proceed to platform-specific instructions below.

---

### Option 2: Platform-Specific Installation

## Windows Installation

### Step 1: Install Visual Studio Build Tools

1. Download [Visual Studio Build Tools](https://visualstudio.microsoft.com/downloads/)
2. Run installer and select:
   - ✅ Desktop development with C++
   - ✅ MSVC v142 or later
   - ✅ Windows 10 SDK
3. Restart your computer after installation

### Step 2: Install CMake

**Option A: Using Chocolatey (Recommended)**
```bash
# Install Chocolatey first if you don't have it
# Then:
choco install cmake
```

**Option B: Manual Download**
1. Download from [cmake.org](https://cmake.org/download/)
2. Run installer
3. Select "Add CMake to system PATH"

### Step 3: Install dlib

```bash
pip install dlib
```

**If you get errors:**

```bash
# Try precompiled wheel
pip install dlib-binary
```

### Step 4: Install face_recognition

```bash
pip install face_recognition
```

### Step 5: Install remaining dependencies

```bash
pip install opencv-python numpy
```

---

## macOS Installation

### Step 1: Install Xcode Command Line Tools

```bash
xcode-select --install
```

### Step 2: Install Homebrew (if not installed)

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

### Step 3: Install CMake

```bash
brew install cmake
```

### Step 4: Install dlib dependencies

```bash
brew install boost
brew install boost-python3
```

### Step 5: Install Python packages

```bash
pip install dlib
pip install face_recognition
pip install opencv-python numpy
```

**If dlib installation fails:**

```bash
# Try with specific flags
CFLAGS="-stdlib=libc++" pip install dlib
```

---

## Linux Installation

### Ubuntu/Debian

```bash
# Step 1: Install system dependencies
sudo apt-get update
sudo apt-get install build-essential cmake
sudo apt-get install libopenblas-dev liblapack-dev
sudo apt-get install libx11-dev libgtk-3-dev
sudo apt-get install python3-dev

# Step 2: Install dlib
pip install dlib

# Step 3: Install face_recognition
pip install face_recognition

# Step 4: Install OpenCV
pip install opencv-python numpy
```

### Fedora/CentOS/RHEL

```bash
# Step 1: Install system dependencies
sudo dnf groupinstall "Development Tools"
sudo dnf install cmake
sudo dnf install openblas-devel lapack-devel
sudo dnf install libX11-devel gtk3-devel
sudo dnf install python3-devel

# Step 2: Install Python packages
pip install dlib
pip install face_recognition
pip install opencv-python numpy
```

### Arch Linux

```bash
# Step 1: Install system dependencies
sudo pacman -S base-devel cmake
sudo pacman -S openblas lapack
sudo pacman -S libx11 gtk3

# Step 2: Install Python packages
pip install dlib
pip install face_recognition
pip install opencv-python numpy
```

---

## 🧪 Testing Your Setup

### Test 1: Check Installations

```bash
python -c "import dlib; print('dlib version:', dlib.__version__)"
python -c "import face_recognition; print('face_recognition installed successfully')"
python -c "import cv2; print('OpenCV version:', cv2.__version__)"
```

All three commands should run without errors.

### Test 2: Test Camera Access

```python
# Save as test_camera.py
import cv2

cap = cv2.VideoCapture(0)
if cap.isOpened():
    print("✅ Camera accessed successfully!")
    ret, frame = cap.read()
    if ret:
        print("✅ Camera can capture frames!")
    else:
        print("❌ Camera opened but cannot capture frames")
    cap.release()
else:
    print("❌ Cannot access camera")
```

Run it:
```bash
python test_camera.py
```

### Test 3: Test Face Detection

```python
# Save as test_face_detection.py
import face_recognition
import cv2

cap = cv2.VideoCapture(0)
print("Press 'q' to quit")

while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    # Detect faces
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    face_locations = face_recognition.face_locations(rgb_frame)
    
    # Draw rectangles around faces
    for (top, right, bottom, left) in face_locations:
        cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
    
    cv2.imshow('Face Detection Test', frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
print("✅ Face detection test complete!")
```

Run it:
```bash
python test_face_detection.py
```

You should see a window with your face outlined in green.

---

## 🐛 Common Issues and Solutions

### Issue 1: "dlib installation failed"

**Symptoms:**
```
ERROR: Failed building wheel for dlib
```

**Solutions:**

**Windows:**
```bash
# Try precompiled binary
pip install dlib-binary

# Or use conda
conda install -c conda-forge dlib
```

**macOS:**
```bash
# Install with specific compiler flags
CFLAGS="-stdlib=libc++" pip install dlib

# Or use conda
conda install -c conda-forge dlib
```

**Linux:**
```bash
# Make sure CMake is installed
sudo apt-get install cmake

# Install with verbose output to see error
pip install dlib --verbose
```

### Issue 2: "No module named 'cv2'"

**Solution:**
```bash
pip uninstall opencv-python
pip install opencv-python-headless
# Or
pip install opencv-python
```

### Issue 3: "Camera not accessible"

**Solutions:**

**Permission Issues:**
```bash
# Linux - add user to video group
sudo usermod -a -G video $USER
# Then logout and login again
```

**macOS - Grant camera permissions:**
1. System Preferences → Security & Privacy → Camera
2. Enable access for Terminal/iTerm

**Windows - Check camera privacy:**
1. Settings → Privacy → Camera
2. Enable "Allow apps to access your camera"

### Issue 4: "Cannot find face in image"

**Solutions:**

1. **Improve lighting** - Face the light source
2. **Move closer** to camera
3. **Remove obstructions** - glasses, hats, masks
4. **Face camera directly** - not at angle
5. **Try again** - it may take a few attempts

### Issue 5: Face recognition too slow

**Solutions:**

```python
# Use smaller image size for detection
# Edit backend/auth/face_auth.py

# Change this line:
small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
# To this:
small_frame = cv2.resize(frame, (0, 0), fx=0.5, fy=0.5)
```

### Issue 6: "ImportError: DLL load failed" (Windows)

**Solution:**

Install Visual C++ Redistributable:
1. Download from [Microsoft](https://support.microsoft.com/en-us/help/2977003/the-latest-supported-visual-c-downloads)
2. Install both x86 and x64 versions
3. Restart computer

---

## 💡 Performance Tips

### Optimize Face Detection

1. **Use good lighting** - Natural light or bright overhead light
2. **Position camera at eye level** - Not looking up or down
3. **Stable position** - Keep head still during capture/verification
4. **Clean camera lens** - Wipe with soft cloth

### Reduce Processing Time

1. **Lower image resolution** in code (see Issue 5 above)
2. **Use CNN model only if needed** - HOG model is faster
3. **Close other applications** using camera
4. **Ensure good CPU/RAM** available

---

## 🔄 Alternative: Skip Face Recognition

If you cannot get face recognition working, don't worry!

### Use Basic Installation Instead

```bash
# Install without face recognition
pip install fastapi uvicorn websockets pydantic python-multipart python-dotenv bcrypt
```

### What You Can Still Do

✅ Create password-based accounts
✅ Login with password
✅ Use all encryption algorithms
✅ Send and receive messages
✅ Full chat functionality

❌ Cannot use face authentication
❌ Cannot create face-only accounts

### Modify Code (Optional)

To disable face recognition UI elements:

**Edit `frontend/index.html`:**
```javascript
// Find and comment out face recognition buttons
// Or add this CSS to hide them:
<style>
  .face-auth-btn { display: none !important; }
</style>
```

---

## 📚 Additional Resources

### Official Documentation

- [dlib Documentation](http://dlib.net/python/index.html)
- [face_recognition Documentation](https://face-recognition.readthedocs.io/)
- [OpenCV Documentation](https://docs.opencv.org/)

### Troubleshooting Resources

- [dlib Installation Issues](https://github.com/davisking/dlib/issues)
- [face_recognition Issues](https://github.com/ageitgey/face_recognition/issues)
- [Stack Overflow: dlib tag](https://stackoverflow.com/questions/tagged/dlib)

### Video Tutorials

- Search YouTube: "install dlib windows/mac/linux"
- Search YouTube: "face_recognition python setup"

---

## ❓ Still Having Issues?

### Getting Help

1. **Check error messages carefully** - They often indicate exactly what's missing
2. **Google the specific error** - Someone likely had the same issue
3. **Open GitHub issue** with:
   - Your operating system and version
   - Python version (`python --version`)
   - Complete error message
   - Steps you've already tried

4. **Consider using Docker** (advanced) - Provides pre-configured environment

### Report a Bug

If you believe there's a bug in the app itself (not installation):

1. Verify face recognition works in test scripts
2. Check browser console (F12) for JavaScript errors
3. Check backend logs for Python errors
4. Open issue on GitHub with details

---

**Once everything is working, enjoy passwordless authentication! 🎉👤**