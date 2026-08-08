# 🚀 Getting Started with NoveMath LMS

**Complete setup guide from zero to running application with content!**

---

## 📋 What You'll Do

1. ✅ Set up Firebase (10 minutes)
2. ✅ Configure your environment (2 minutes)
3. ✅ Test the connection (1 minute)
4. ✅ Create admin account (1 minute)
5. ✅ Import Quadratic Equations module (1 minute)
6. ✅ Start using NoveMath! 🎉

**Total Time: ~15 minutes**

---

## Step 1: Set Up Firebase (10 min)

### 1.1 Create Firebase Project
1. Go to: https://console.firebase.google.com/
2. Click: **"Add project"**
3. Name: `novemath` (or your choice)
4. Disable Google Analytics (optional)
5. Click: **"Create project"**

### 1.2 Enable Firestore Database
1. Left sidebar: **Build** > **Firestore Database**
2. Click: **"Create database"**
3. Select: **"Start in production mode"**
4. Location: Choose closest region (e.g., `us-central1`)
5. Click: **"Enable"**
6. Wait 30-60 seconds...

### 1.3 Enable Authentication
1. Left sidebar: **Build** > **Authentication**
2. Click: **"Get started"**
3. Enable: **Email/Password** provider
4. Click: **"Save"**

### 1.4 Download Credentials
1. Click: **⚙️ gear icon** > **Project settings**
2. Go to: **"Service accounts"** tab
3. Click: **"Generate new private key"**
4. Click: **"Generate key"** (downloads JSON file)
5. Rename file to: `firebase-credentials.json`
6. Move to: `d:\NoveMath\firebase-credentials.json`

⚠️ **IMPORTANT:** Never share or commit this file!

---

## Step 2: Configure Environment (2 min)

### 2.1 Create .env File
```powershell
cd d:\NoveMath
copy .env.example .env
```

### 2.2 Generate Secret Key
```powershell
python -c "import secrets; print(secrets.token_hex(32))"
```

### 2.3 Edit .env File
Open `.env` in notepad and update:

```env
SECRET_KEY=<paste-generated-key-here>
FLASK_ENV=development
FIREBASE_CREDENTIALS_PATH=firebase-credentials.json
FLASK_APP=app.py
```

**Example:**
```env
SECRET_KEY=a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
FLASK_ENV=development
FIREBASE_CREDENTIALS_PATH=firebase-credentials.json
FLASK_APP=app.py
```

---

## Step 3: Install Dependencies (2 min)

```powershell
# Create virtual environment
python -m venv .venv

# Activate it
.venv\Scripts\activate

# Install packages
pip install -r requirements.txt
```

---

## Step 4: Test Firebase Connection (1 min)

```powershell
python scripts\test_firebase.py
```

**Expected Output:**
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

==============================================================
✅ All tests passed! Firebase is configured correctly.
==============================================================
```

✅ **If you see this, you're ready to continue!**

---

## Step 5: Create Admin Account (1 min)

```powershell
python scripts\init_firestore.py
```

**Enter:**
- Email: `admin@novemath.com` (or your email)
- Password: Choose a strong password (min 6 chars)
- Username: `admin`

**Output:**
```
Admin user created successfully!
Email: admin@novemath.com
Password: (your password)
Role: admin
```

---

## Step 6: Create Firestore Indexes (2 min)

Firestore needs indexes for complex queries. Create them now to avoid errors later.

### Option 1: Use the Link (Easiest)

When you first access the leaderboard, you'll get an error with a link. **Just click that link** and Firebase will create the index automatically.

### Option 2: Create Manually

1. Go to: Firebase Console > **Firestore Database** > **Indexes**
2. Click: **"Create Index"**

**Index 1: Users Leaderboard**
- Collection ID: `users`
- Fields to index:
  - `role` → Ascending
  - `xp` → Descending
- Click: **"Create"**

**Index 2: Lessons by Module**
- Collection ID: `lessons`
- Fields to index:
  - `module_id` → Ascending
  - `order` → Ascending
- Click: **"Create"**

**Index 3: Lesson Parts**
- Collection ID: `lesson_parts`
- Fields to index:
  - `lesson_id` → Ascending
  - `order` → Ascending
- Click: **"Create"**

Wait 2-3 minutes for indexes to build (status: "Building" → "Enabled")

---

## Step 7: Import Content Module (1 min)

Now import the complete Grade 9 Quadratic Equations module:

```powershell
python scripts\import_quadratic_module.py
```

**This creates:**
- ✅ 1 Module (Solving Quadratic Equations)
- ✅ 4 Lessons (Introduction, Extraction, Factoring, Advanced)
- ✅ 12 Lesson Parts (detailed content)
- ✅ 4 Knowledge Checks (2-3 questions each)
- ✅ 1 Pre-Test (30 questions)
- ✅ 1 Post-Test (30 questions)

**Output:**
```
======================================================================
  IMPORTING GRADE 9 QUADRATIC EQUATIONS MODULE
======================================================================

[1/6] Creating Module...
      ✓ Module created: [id]

[2/6] Creating Lessons...
      ✓ Created 4 lessons

[3/6] Creating Lesson Parts...
      ✓ Total parts created: 12

[4/6] Creating Knowledge Checks...
      ✓ Created 4 knowledge checks

[5/6] Creating Pre-Test...
      ✓ Pre-test created: [id]

[6/6] Creating Post-Test...
      ✓ Post-test created: [id]

======================================================================
  ✅ MODULE IMPORTED SUCCESSFULLY!
======================================================================
```

---

## Step 8: Start the Application! 🎉

```powershell
python app.py
```

**Output:**
```
 * Serving Flask app 'app'
 * Debug mode: on
WARNING: This is a development server.
 * Running on http://127.0.0.1:5000
Press CTRL+C to quit
```

**Open your browser:**
http://localhost:5000

---

## Step 9: Login and Explore!

### Login as Admin
1. Go to: http://localhost:5000/auth/login
2. Email: `admin@novemath.com`
3. Password: (your password)

**What you can do:**
- ✅ View admin dashboard
- ✅ See module statistics
- ✅ Monitor student progress
- ✅ View all content

### Create Student Account
1. Go to: http://localhost:5000/auth/register
2. Fill in student details
3. Login as student

**What students can do:**
- ✅ Take Pre-Test
- ✅ Browse modules
- ✅ Complete lessons
- ✅ Take knowledge checks
- ✅ Earn XP
- ✅ View leaderboard
- ✅ Take Post-Test

---

## 🎓 Using the LMS

### As a Student:

1. **Dashboard** - View your progress, XP, level
2. **Browse Modules** - See available courses
3. **Start Module** - Begin "Solving Quadratic Equations"
4. **Take Pre-Test** (Optional) - Assess initial knowledge
5. **Complete Lessons** - Go through 4 lessons sequentially
6. **Knowledge Checks** - Test understanding after each lesson
7. **Take Post-Test** - Final assessment
8. **Earn Rewards** - Get XP, badges, level up!

### As an Admin:

1. **Dashboard** - System overview
2. **Modules** - Manage all courses
3. **Students** - View student list and progress
4. **Analytics** - Track engagement and performance
5. **Upload Content** - (Disabled - no storage)

---

## 🐛 Troubleshooting

### Port 5000 Already in Use
```powershell
# Kill the process or change port in app.py
```

### Can't Login
- Check Firebase Console > Authentication > Users
- Verify email/password are correct
- Check browser console for errors

### Module Not Appearing
- Check Firebase Console > Firestore > `modules` collection
- Verify `is_published` is `true`
- Re-run import script

### Leaderboard Error
- Create the required index (see Step 6)
- Or click the link in the error message

### "No module named X"
```powershell
.venv\Scripts\activate
pip install -r requirements.txt
```

---

## 📊 What's in the Database?

### Collections Created:

| Collection | Documents | Description |
|-----------|-----------|-------------|
| `users` | 1+ | Admin and student accounts |
| `modules` | 1 | Quadratic Equations module |
| `lessons` | 4 | Four lessons |
| `lesson_parts` | 12 | Content sections |
| `knowledge_checks` | 4 | Assessment quizzes |
| `pretests` | 1 | 30-question pre-test |
| `posttests` | 1 | 30-question post-test |
| `progress` | 0+ | Student progress tracking |
| `badges` | 0+ | Student achievements |
| `announcements` | 0+ | System announcements |

---

## 🎯 Next Steps

### Add More Content
1. Get more PDFs for different topics
2. Use `import_quadratic_module.py` as a template
3. Create new import scripts for each module

### Customize
1. Edit `config.py` to adjust XP values
2. Modify lesson content in Firestore Console
3. Update styling in `static/css/style.css`

### Deploy to Production
1. See `README.md` for Railway deployment guide
2. Update security rules for production
3. Enable Firebase App Check
4. Set up proper domain

---

## ✅ Success Checklist

- [ ] Firebase project created
- [ ] Firestore Database enabled
- [ ] Authentication enabled
- [ ] Credentials downloaded
- [ ] `.env` file configured
- [ ] Dependencies installed
- [ ] Firebase test passed ✅
- [ ] Admin account created
- [ ] Indexes created
- [ ] Module imported successfully
- [ ] Application running on localhost:5000
- [ ] Successfully logged in
- [ ] Explored student dashboard
- [ ] Completed a lesson
- [ ] Took a knowledge check

---

## 🎉 Congratulations!

You now have a fully functional Learning Management System with:
- ✅ User authentication
- ✅ Complete Grade 9 Math module
- ✅ Interactive lessons
- ✅ Assessments and quizzes
- ✅ Gamification (XP, levels)
- ✅ Progress tracking
- ✅ Leaderboard

**Happy Teaching and Learning! 📚✨**

---

## 📖 Additional Resources

- **`README.md`** - Full project documentation
- **`SETUP_NO_STORAGE.md`** - Setup without Firebase Storage
- **`HOW_TO_IMPORT_MODULE.md`** - Detailed import guide
- **`QUADRATIC_EQUATIONS_MODULE_GUIDE.md`** - Full module content
- **`firebase_setup.md`** - Complete Firebase setup guide
- **`QUICKSTART.md`** - Alternative quick start guide

---

**Need help?** Check the troubleshooting sections in the documentation above!
