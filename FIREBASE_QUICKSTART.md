# 🔥 Firebase Setup - Visual Step-by-Step Guide

**Total Time: 10 minutes** | For NoveMath LMS

---

## 📋 What You Need

- [ ] Google account
- [ ] Python 3.9+ installed
- [ ] NoveMath project downloaded
- [ ] 10 minutes of your time

---

## 🚀 Step-by-Step Setup

### Step 1: Create Firebase Project (2 min)

1. **Go to Firebase Console**
   - Open: https://console.firebase.google.com/
   - Click: **"Add project"** (big blue button)

2. **Name Your Project**
   - Enter: `novemath-lms` (or any name you like)
   - Click: **Continue**

3. **Google Analytics** (Optional)
   - Toggle OFF if you don't need analytics
   - Click: **Create project**
   - Wait 30 seconds... ☕
   - Click: **Continue**

✅ **You're now in your Firebase project dashboard!**

---

### Step 2: Enable Firestore Database (2 min)

1. **Navigate to Firestore**
   - Left sidebar: Click **"Build"**
   - Click: **"Firestore Database"**
   - Click: **"Create database"** button

2. **Choose Mode**
   - Select: **"Start in production mode"**
   - Click: **Next**

3. **Select Location**
   - Choose closest region (e.g., `us-central1`)
   - Click: **Enable**
   - Wait for setup... (30-60 seconds)

✅ **Firestore is ready!**

---

### Step 3: Enable Authentication (1 min)

1. **Navigate to Authentication**
   - Left sidebar: **Build** > **Authentication**
   - Click: **"Get started"**

2. **Enable Email/Password**
   - Find: **Email/Password** provider
   - Click on it
   - Toggle: **"Enable"** switch
   - Click: **Save**

✅ **Authentication is active!**

---

### Step 4: Enable Storage (1 min)

1. **Navigate to Storage**
   - Left sidebar: **Build** > **Storage**
   - Click: **"Get started"**

2. **Choose Mode**
   - Select: **"Start in production mode"**
   - Click: **Next**

3. **Select Location**
   - Use same location as Firestore
   - Click: **Done**

✅ **Storage is enabled!**

---

### Step 5: Download Credentials (2 min)

This is the most important step! 🔑

1. **Open Project Settings**
   - Click: **⚙️ Gear icon** next to "Project Overview"
   - Select: **Project settings**

2. **Go to Service Accounts**
   - Click: **"Service accounts"** tab (top menu)
   - You'll see: "Firebase Admin SDK"

3. **Generate Private Key**
   - Click: **"Generate new private key"** button
   - A warning popup appears
   - Click: **"Generate key"**
   - A JSON file downloads automatically

4. **Save the File**
   - Find the downloaded file (usually in Downloads folder)
   - Rename it to: `firebase-credentials.json`
   - Move it to your NoveMath project root folder

📁 **File location should be:**
```
d:\NoveMath\firebase-credentials.json
```

⚠️ **IMPORTANT:** Never share this file or commit it to Git!

---

### Step 6: Get Storage Bucket Name (30 sec)

1. **Still in Project Settings**
   - Click: **"General"** tab (top menu)
   - Scroll down to **"Your apps"** section

2. **Copy Storage Bucket**
   - Look for: **"Storage bucket"**
   - Copy the value (format: `project-id.appspot.com`)
   - Save it for next step!

Example: `novemath-lms.appspot.com`

---

### Step 7: Configure Environment File (1 min)

1. **Copy Example File**
   ```powershell
   cd d:\NoveMath
   copy .env.example .env
   ```

2. **Edit .env File**
   - Open: `.env` in any text editor
   - Update these values:

   ```env
   SECRET_KEY=your-secret-key-here
   FLASK_ENV=development
   FIREBASE_CREDENTIALS_PATH=firebase-credentials.json
   FIREBASE_STORAGE_BUCKET=your-project-id.appspot.com
   ```

3. **Generate Secret Key**
   Run this command to generate a secure secret key:
   ```powershell
   python -c "import secrets; print(secrets.token_hex(32))"
   ```
   Copy the output and paste as SECRET_KEY

4. **Update Storage Bucket**
   Replace `your-project-id.appspot.com` with your actual bucket name from Step 6

**Example .env file:**
```env
SECRET_KEY=a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
FLASK_ENV=development
FIREBASE_CREDENTIALS_PATH=firebase-credentials.json
FIREBASE_STORAGE_BUCKET=novemath-lms.appspot.com
```

---

### Step 8: Test Your Setup! (1 min)

1. **Install Python Dependencies**
   ```powershell
   cd d:\NoveMath
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Run Test Script**
   ```powershell
   python scripts\test_firebase.py
   ```

3. **Expected Output:**
   ```
   ==============================================================
   Testing Firebase/Firestore Connection
   ==============================================================

   [1/5] Checking environment variables...
     ✓ FIREBASE_CREDENTIALS_PATH: firebase-credentials.json
     ✓ FIREBASE_STORAGE_BUCKET: novemath-lms.appspot.com

   [2/5] Checking Firebase credentials file...
     ✓ Credentials file found: firebase-credentials.json
     ✓ Project ID: novemath-lms

   [3/5] Initializing Firebase...
     ✓ Firebase initialized successfully

   [4/5] Testing Firestore connection...
     ✓ Firestore client created
     ✓ Connected to Firestore
     ℹ No collections yet (will be created automatically)

   [5/5] Testing Firebase Storage connection...
     ✓ Storage bucket: novemath-lms.appspot.com

   ==============================================================
   ✅ All tests passed! Firebase is configured correctly.
   ==============================================================
   ```

4. **If You See ✅ All Tests Passed:**
   - Congratulations! Firebase is set up correctly! 🎉

5. **If You See Errors:**
   - Check each step carefully
   - Make sure `firebase-credentials.json` is in the right place
   - Verify `.env` file values match your Firebase project
   - See troubleshooting section below

---

## 🎯 Next Steps

### Create Your Admin Account

```powershell
python scripts\init_firestore.py
```

Enter:
- Admin email: `admin@novemath.com` (or your email)
- Password: Choose a strong password (min 6 characters)
- Username: `admin`

### Start the Application

```powershell
python app.py
```

Open browser: **http://localhost:5000**

---

## 🛡️ Security Rules (Important!)

Before using in production, update Firebase security rules:

### Firestore Rules

1. Go to: Firebase Console > **Firestore Database** > **Rules** tab
2. Copy rules from: `firebase_setup.md` (Step 2 in that file)
3. Click: **Publish**

### Storage Rules

1. Go to: Firebase Console > **Storage** > **Rules** tab
2. Copy rules from: `firebase_setup.md` (Step 4 in that file)
3. Click: **Publish**

---

## 🐛 Troubleshooting

### ❌ "Credentials file not found"

**Solution:**
- Check file name is exactly: `firebase-credentials.json` (no spaces)
- Check file is in project root: `d:\NoveMath\`
- Don't put it in a subfolder

### ❌ "Failed to initialize Firebase"

**Solution:**
- Open `firebase-credentials.json` in text editor
- Make sure it's valid JSON (starts with `{` and ends with `}`)
- Re-download from Firebase Console if corrupted

### ❌ "Storage bucket not found"

**Solution:**
- Check `.env` file has correct bucket name
- Format should be: `project-id.appspot.com`
- No `https://` or trailing `/`

### ❌ "Permission denied"

**Solution:**
- Make sure Firestore, Auth, and Storage are enabled
- Check you're using the right credentials file
- Try regenerating the service account key

### ❌ "Module 'firebase_admin' not found"

**Solution:**
```powershell
pip install firebase-admin
```

### ❌ Port 5000 already in use

**Solution:**
- Close other applications using port 5000
- Or edit `app.py` and change port to 5001

---

## 📚 Additional Resources

- **Full Documentation:** See `README.md`
- **Detailed Firebase Guide:** See `firebase_setup.md`
- **Quick Start Guide:** See `QUICKSTART.md`
- **Firebase Documentation:** https://firebase.google.com/docs
- **Firestore Quickstart:** https://firebase.google.com/docs/firestore/quickstart

---

## ✅ Verification Checklist

Before moving forward, verify:

- [ ] Firebase project created
- [ ] Firestore Database enabled
- [ ] Authentication enabled (Email/Password)
- [ ] Storage enabled
- [ ] `firebase-credentials.json` downloaded and placed in project root
- [ ] Storage bucket name copied
- [ ] `.env` file created and configured
- [ ] Test script shows ✅ All tests passed
- [ ] Admin account created
- [ ] Application runs without errors

---

## 🎉 Success!

If everything is checked above, you're ready to use NoveMath LMS!

**Next:** Upload a PDF or create modules manually from the admin dashboard.

**Questions?** Check the troubleshooting section or review the detailed guides.

---

**Happy Teaching! 📚✨**
