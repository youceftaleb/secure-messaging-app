# 📖 User Guide

Complete guide to using Secure Messaging App.

## 🎯 Quick Start

1. **Register** an account
2. **Login** with credentials
3. **Configure** encryption
4. **Start** chatting!

---

## 👤 Creating an Account

### Method 1: Password-Based (Traditional)

1. Click **"🆕 Create Account"**
2. Enter your username
3. Select **"🔑 Password-based"**
4. Enter password (minimum 4 characters)
5. Confirm password
6. Click **"✅ Register"**

**Pros:**
- ✅ Works without camera
- ✅ Device independent
- ✅ Easy to use

**Cons:**
- ⚠️ Must remember password

### Method 2: Face-Only (Passwordless)

**Requires webcam**

1. Click **"🆕 Create Account"**
2. Enter your username
3. Select **"👤 Face-only"**
4. Click **"✅ Register"**
5. Allow camera access when prompted
6. Position face in camera view
7. Click **"📸 Capture Face"**
8. Wait for confirmation

**Pros:**
- ✅ No password to remember
- ✅ Biometric security
- ✅ Quick login

**Cons:**
- ⚠️ Requires camera
- ⚠️ Needs good lighting

**Tips for face registration:**
- Use good lighting
- Face camera directly
- Remove hats/glasses (unless you'll wear them every time)
- Only one face should be visible
- Hold steady while capturing

---

## 🔓 Logging In

### Password Login

1. Enter your **username**
2. Enter your **password**
3. Click **"🔓 Login with Password"**

### Face Login

1. Click **"👤 Login with Face"**
2. Enter your **username**
3. Camera opens automatically
4. Position your face
5. Click **"🔍 Verify Face"**
6. Wait for verification

**Important:**
- Face-only accounts **cannot** use password login
- Password accounts can optionally add face login later

---

## 🔐 Encryption Configuration

After logging in, choose your encryption method:

### 1. Caesar Cipher

**Description:** Shifts each letter by a fixed number

**How to configure:**
1. Select "Caesar Cipher"
2. Choose shift value (1-25)
3. Click "🚀 Start Chat"

**Example:**
- Shift: 3
- "HELLO" → "KHOOR"

**Best for:** Learning, simple messages

**Security:** ⭐ Low

### 2. Vigenère Cipher

**Description:** Uses a keyword for encryption

**How to configure:**
1. Select "Vigenère Cipher"
2. Enter keyword (e.g., "SECRET")
3. Click "🚀 Start Chat"

**Example:**
- Keyword: "SECRET"
- "HELLO" → "ZINCS"

**Best for:** Better than Caesar, still educational

**Security:** ⭐⭐ Medium-Low

### 3. Substitution Cipher

**Description:** Replaces each letter with another letter

**How to configure:**
1. Select "Substitution Cipher"
2. Click **"🎲 Generate Random Key"** (recommended)
3. Or enter custom 26-letter key
4. Click "🚀 Start Chat"

**Example:**
- Key: "QWERTYUIOPASDFGHJKLZXCVBNM"
- "HELLO" → "ITSSG"

**Best for:** Higher security than Caesar/Vigenère

**Security:** ⭐⭐⭐ Medium

### 4. Transposition Cipher

**Description:** Rearranges letters in columns

**How to configure:**
1. Select "Transposition Cipher"
2. Set number of columns (2-20)
3. Click "🚀 Start Chat"

**Example:**
- Columns: 5
- "HELLO WORLD" → scrambled text

**Best for:** Different approach from substitution

**Security:** ⭐⭐ Medium-Low

### 5. RSA Encryption

**Description:** Public-key cryptography (asymmetric)

**How to configure:**
1. Select "RSA"
2. Keys generated automatically
3. Click "🚀 Start Chat"

**How it works:**
- Each user has public and private key pair
- Your public key sent to others
- Messages encrypted with recipient's public key
- Only recipient can decrypt with their private key

**Best for:** Maximum security, realistic encryption

**Security:** ⭐⭐⭐⭐⭐ High

**Note:** Slightly slower than other methods

### ⚠️ Important: Key Coordination

**For symmetric ciphers** (Caesar, Vigenère, Substitution, Transposition):
- All users must use **same algorithm**
- All users must use **same key**
- Mismatched settings = garbled messages

**For RSA:**
- Key exchange is automatic
- No manual coordination needed

---

## 💬 Using the Chat

### Sending Messages

1. **Choose recipient:**
   - "🌐 All Users" - Broadcast to everyone
   - Specific user - Private message

2. **Type your message** in input field

3. **Send:**
   - Press **Enter** key
   - Or click **"📤 Send"** button

### Message Types

**Your messages:**
- Appear on the **right** side
- **Blue** background
- Show "You" or "You → [recipient]"

**Other users' messages:**
- Appear on the **left** side
- **Green** background
- Show sender's username

**System messages:**
- Appear in **center**
- **Gray** text
- Show connection status, notifications

### Private vs Broadcast

**Broadcast (All Users):**
```
You: Hello everyone!
```
Everyone in the chat sees this message.

**Private Message:**
```
You → Bob: Hi Bob, this is private!
```
Only Bob sees this message.

### Connected Users

The recipient dropdown shows all online users:
- Updates automatically when users connect/disconnect
- Your username is not shown in list
- System messages notify about connections

---

## 🛠️ Optional Features

### Adding Face to Password Account

If you registered with password but want to add face:

1. After selecting encryption, look for:
   **"👤 Register Face (Optional)"**
2. Click the button
3. Camera opens
4. Capture your face
5. Or click "⏭️ Skip" to skip

**Benefit:** Can now login with either password or face!

---

## 💡 Tips & Best Practices

### For Better Security

1. **Use RSA** for sensitive communications
2. **Coordinate settings** with your contacts before chatting
3. **Don't share encryption keys** publicly
4. **Use strong passwords** (if using password auth)
5. **Verify recipient** before sending sensitive info

### For Better Performance

1. **Use Caesar or Transposition** for fastest encryption
2. **RSA is slower** but more secure - worth it for important messages
3. **Private messages** use less bandwidth than broadcast

### For Face Authentication

1. **Good lighting** is crucial
2. **Same conditions** as registration work best
3. **Face camera directly**
4. **Have a password backup** (create password account)

---

## 🔍 Understanding Encryption

### How Messages Are Encrypted

```
You type: "Hello World"
        ↓
[Encryption with your algorithm + key]
        ↓
Encrypted: "Khoor Zruog" (Caesar, key=3)
        ↓
[Sent to recipient]
        ↓
[Decryption with same algorithm + key]
        ↓
Recipient sees: "Hello World"
```

### Symmetric vs Asymmetric

**Symmetric (Caesar, Vigenère, Substitution, Transposition):**
- Same key for encryption and decryption
- Must share key securely
- Faster
- Simpler

**Asymmetric (RSA):**
- Public key encrypts, private key decrypts
- No need to share private key
- Slower
- More secure

---

## 🎓 Learning Use Cases

### Educational Scenarios

**Scenario 1: Compare Algorithms**
1. Test Caesar with different keys
2. Try Vigenère with various keywords
3. Compare security and speed
4. See which is easier to break

**Scenario 2: Key Exchange Problem**
1. Try symmetric cipher with wrong key
2. See garbled messages
3. Understand importance of secure key exchange
4. Compare to RSA's automatic key exchange

**Scenario 3: Cryptanalysis**
1. Send messages with Caesar
2. Try to decrypt without knowing key
3. Learn about frequency analysis
4. Understand cipher weaknesses

---

## ❓ Frequently Asked Questions

**Q: Can I change encryption after starting chat?**

A: No. You must logout and reconfigure. All users must reconfigure together.

**Q: Can I use different encryption than my contacts?**

A: No. All participants must use the same algorithm and key (except RSA which handles this automatically).

**Q: What if I forget my password?**

A: Currently no password recovery. If you registered with face, use face login instead. Otherwise, create new account.

**Q: Are my messages saved?**

A: No. Messages exist only during the session. After logout, all messages are deleted.

**Q: Can I have both password and face?**

A: Yes! Register with password, then add face in encryption config screen.

**Q: Which encryption is best?**

A: For learning: Try all! For security: RSA. For speed: Caesar or Transposition.

**Q: Do I need a camera?**

A: Only if you want face authentication. Password authentication works without camera.

**Q: Can face-only accounts use password login?**

A: No. Face-only accounts can ONLY login with face. Choose password+face option if you want both.

---

## 🆘 Need Help?

- **Troubleshooting:** See [INSTALLATION.md](INSTALLATION.md#troubleshooting)
- **Technical Details:** See [docs/user_manual.pdf](docs/user_manual.pdf)
- **Issues:** Open issue on GitHub
- **Face Recognition:** See [FACE_RECOGNITION_SETUP.md](FACE_RECOGNITION_SETUP.md)

---

**Ready to chat securely!** 🔐💬