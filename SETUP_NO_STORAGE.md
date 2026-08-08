# 🔥 Firebase Setup WITHOUT Storage

**Quick Setup for NoveMath LMS (No PDF Upload)**

Since you won't be uploading PDFs, you don't need Firebase Storage. This makes setup simpler and **completely free** (no payment method needed)!

---

## ✅ What You Need

- ✅ Firestore Database (for storing data)
- ✅ Firebase Authentication (for login/registration)
- ❌ Firebase Storage (NOT NEEDED - removed from codebase)

---

## 🚀 Setup Steps

### Step 1: Create Firebase Project (2 min)

1. Go to: https://console.firebase.google.com/
2. Click: **"Add project"**
3. Name: `NoveMath` (or your choice)
4. Google Analytics: **Disable** (toggle off)
5. Click: **"Create project"**
6. Wait 30 seconds... then click **"Continue"**

✅ **Project created!**

---

### Step 2: Enable Firestore Database (2 min)

1. Left sidebar: **Build** > **Firestore Database**
2. Click: **"Create database"**
3. Mode: Select **"Start in production mode"**
4. Location: Choose closest region (e.g., `us-central1`)
5. Click: **"Enable"**
6. Wait 30-60 seconds...

✅ **Firestore enabled!**

---

### Step 3: Enable Authentication (1 min)

1. Left sidebar: **Build** > **Authentication**
2. Click: **"Get started"**
3. Find: **Email/Password** provider
4. Click on it
5. Toggle: **Enable** switch ON
6. Click: **"Save"**

✅ **Authentication enabled!**

---

### Step 4: Download Credentials (2 min)

**This is the most important step!** 🔑

1. Click: **⚙️ Gear icon** (top left) > **Project settings**
2. Click: **"Service accounts"** tab
3. Click: **"Generate new private key"** button
4. Click: **"Generate key"** (in popup)
5. A JSON file downloads automatically

**Save the file:**
- Rename it to: `firebase-credentials.json`
- Move it to: `d:\NoveMath\firebase-credentials.json`

⚠️ **IMPORTANT:** Keep this file secret! Never share or commit to Git!

---

### Step 5: Configure Environment (1 min)

1. **Copy example file:**
   ```powershell
   cd d:\NoveMath
   copy .env.example .env
   ```

2. **Generate secret key:**
   ```powershell
   python -c "import secrets; print(secrets.token_hex(32))"
   ```

3. **Edit .env file:**
   Open `.env` in notepad and update:

   ```env
   SECRET_KEY=<paste-the-generated-key-here>
   FLASK_ENV=development
   FIREBASE_CREDENTIALS_PATH=firebase-credentials.json
   FLASK_APP=app.py
   ```

✅ **Configuration complete!**

---

### Step 6: Install Dependencies (2 min)

```powershell
cd d:\NoveMath

# Create virtual environment
python -m venv .venv

# Activate it
.venv\Scripts\activate

# Install packages
pip install -r requirements.txt
```

✅ **Dependencies installed!**

---

### Step 7: Test Firebase Connection (1 min)

```powershell
python scripts\test_firebase.py
```

**Expected output:**
```
==============================================================
Testing Firebase/Firestore Connection
==============================================================

[1/4] Checking environment variables...
  ✓ FIREBASE_CREDENTIALS_PATH: firebase-credentials.json

[2/4] Checking Firebase credentials file...
  ✓ Credentials file found: firebase-credentials.json
  ✓ Project ID: novemath

[3/4] Initializing Firebase...
  ✓ Firebase initialized successfully

[4/4] Testing Firestore connection...
  ✓ Firestore client created
  ✓ Connected to Firestore
  ℹ No collections yet (will be created automatically)

==============================================================
✅ All tests passed! Firebase is configured correctly.
==============================================================

Note: Firebase Storage is disabled. PDF upload feature not available.
```

✅ **Firebase is working!**

---

### Step 8: Create Admin Account (1 min)

```powershell
python scripts\init_firestore.py
```

When prompted:
- Email: `admin@novemath.com` (or your email)
- Password: Choose a strong password (min 6 chars)
- Username: `admin`

✅ **Admin account created!**

---

### Step 9: Run the Application! 🎉

```powershell
python app.py
```

Open browser: **http://localhost:5000**

✅ **You're ready to go!**

---

## 🎓 How to Add Content (Without PDF Upload)

Since we removed PDF upload, you'll add content manually:

### Option 1: Manual Entry via Admin Dashboard
1. Login as admin
2. Go to Admin Dashboard
3. Create modules manually
4. Create lessons for each module
5. Add lesson content
6. Create knowledge check questions

### Option 2: Direct Firestore Entry
1. Go to Firebase Console > Firestore Database
2. Create documents directly in collections:
   - `modules`
   - `lessons`
   - `lesson_parts`
   - `knowledge_checks`
   - `pretests`
   - `posttests`

### Option 3: Import Script (Future)
You can create a Python script to import data from JSON/CSV files.

---

## 📋 What's Removed

These features are **not available** without Storage:
- ❌ PDF upload
- ❌ Automatic content extraction from PDFs
- ❌ File storage for user uploads
- ❌ Profile picture uploads

These features **still work perfectly**:
- ✅ User authentication (login/register)
- ✅ Student dashboard
- ✅ Modules and lessons (manually created)
- ✅ Knowledge checks
- ✅ Pre-tests and post-tests
- ✅ XP and leveling system
- ✅ Coins and rewards
- ✅ Leaderboard
- ✅ Badges
- ✅ Progress tracking
- ✅ Admin dashboard
- ✅ All gamification features

---

## 🐛 Troubleshooting

### ❌ "Credentials file not found"
- Check file is named exactly: `firebase-credentials.json`
- Check location: `d:\NoveMath\firebase-credentials.json`
- No spaces in filename

### ❌ "Failed to initialize Firebase"
- Open `firebase-credentials.json` in text editor
- Make sure it's valid JSON (starts with `{`)
- Re-download if corrupted

### ❌ "Environment variable not set"
- Check `.env` file exists in project root
- Check `FIREBASE_CREDENTIALS_PATH=firebase-credentials.json` is in `.env`
- No extra spaces or quotes

### ❌ "Permission denied"
- Make sure Firestore and Authentication are enabled in Firebase Console
- Check you're logged in with the correct account

---

## 🔒 Security Rules (Important!)

Before using with real students, add security rules:

### Firestore Security Rules

1. Go to: Firebase Console > **Firestore Database** > **Rules** tab
2. Paste this and click **Publish**:

```javascript
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    // Helper function to check if user is admin
    function isAdmin() {
      return request.auth != null && 
             get(/databases/$(database)/documents/users/$(request.auth.uid)).data.role == 'admin';
    }
    
    // Users - can read own data
    match /users/{userId} {
      allow read: if request.auth != null && request.auth.uid == userId;
      allow write: if request.auth != null && request.auth.uid == userId;
      allow read, write: if isAdmin();
    }
    
    // Modules, lessons, etc - students read, admins write
    match /modules/{document=**} {
      allow read: if request.auth != null;
      allow write: if isAdmin();
    }
    
    match /lessons/{document=**} {
      allow read: if request.auth != null;
      allow write: if isAdmin();
    }
    
    match /lesson_parts/{document=**} {
      allow read: if request.auth != null;
      allow write: if isAdmin();
    }
    
    match /knowledge_checks/{document=**} {
      allow read: if request.auth != null;
      allow write: if isAdmin();
    }
    
    match /pretests/{document=**} {
      allow read: if request.auth != null;
      allow write: if isAdmin();
    }
    
    match /posttests/{document=**} {
      allow read: if request.auth != null;
      allow write: if isAdmin();
    }
    
    // Answers - users can write their own
    match /knowledge_check_answers/{answerId} {
      allow read, write: if request.auth != null && 
                          resource.data.user_id == request.auth.uid;
      allow read, write: if isAdmin();
    }
    
    match /pretest_answers/{answerId} {
      allow read, write: if request.auth != null && 
                          resource.data.user_id == request.auth.uid;
      allow read, write: if isAdmin();
    }
    
    match /posttest_answers/{answerId} {
      allow read, write: if request.auth != null && 
                          resource.data.user_id == request.auth.uid;
      allow read, write: if isAdmin();
    }
    
    // Progress - users can read/write own
    match /progress/{userId} {
      allow read, write: if request.auth != null && request.auth.uid == userId;
      allow read: if isAdmin();
    }
    
    // Badges, announcements, challenges - all can read, admins write
    match /badges/{document=**} {
      allow read: if request.auth != null;
      allow write: if isAdmin();
    }
    
    match /announcements/{document=**} {
      allow read: if request.auth != null;
      allow write: if isAdmin();
    }
    
    match /daily_challenges/{document=**} {
      allow read: if request.auth != null;
      allow write: if isAdmin();
    }
    
    match /weekly_challenges/{document=**} {
      allow read: if request.auth != null;
      allow write: if isAdmin();
    }
  }
}
```

---

## ✅ Setup Checklist

- [ ] Firebase project created
- [ ] Firestore Database enabled
- [ ] Authentication enabled (Email/Password)
- [ ] Credentials file downloaded and placed
- [ ] `.env` file configured
- [ ] Dependencies installed
- [ ] Test script passed ✅
- [ ] Admin account created
- [ ] Application running
- [ ] Security rules published

---

## 🎉 Success!

You're all set! The application is running without Firebase Storage.

**To add content:** You'll need to create modules and lessons manually through the admin interface or directly in Firestore.

**Next steps:**
1. Login as admin
2. Explore the dashboard
3. Create your first module manually
4. Add lessons and content
5. Create knowledge check questions

---

## 💰 Cost

**100% FREE!** 🎉

Firebase Spark (free) plan includes:
- ✅ 1GB Firestore storage
- ✅ 50,000 reads/day
- ✅ 20,000 writes/day
- ✅ Unlimited authentication

Perfect for educational use!

---

**Questions?** Check `README.md` or the other setup guides for more details.

**Happy Teaching! 📚✨**
