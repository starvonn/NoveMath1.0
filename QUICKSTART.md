# NoveMath LMS - Quick Start Guide

Get NoveMath LMS up and running in 10 minutes!

## Prerequisites

- Python 3.8 or higher
- A Google/Firebase account
- Git (optional)

## Step 1: Install Dependencies (2 minutes)

```bash
# Navigate to project directory
cd NoveMath

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Step 2: Set Up Firebase (5 minutes)

### 2.1 Create Firebase Project

1. Go to https://console.firebase.google.com/
2. Click "Add project"
3. Name it "NoveMath" (or your choice)
4. Click through the setup wizard

### 2.2 Enable Required Services

**Enable Firestore:**
- Go to Build > Firestore Database
- Click "Create database"
- Choose "Start in production mode"
- Select your location
- Click "Enable"

**Enable Authentication:**
- Go to Build > Authentication
- Click "Get started"
- Enable "Email/Password"
- Click "Save"

**Enable Storage:**
- Go to Build > Storage
- Click "Get started"
- Choose "Start in production mode"
- Click "Done"

### 2.3 Get Credentials

1. Click gear icon ⚙️ > Project settings
2. Go to "Service accounts" tab
3. Click "Generate new private key"
4. Click "Generate key"
5. Save the downloaded JSON file as `firebase-credentials.json` in your project root

### 2.4 Get Storage Bucket Name

1. In Project Settings > General tab
2. Copy your "Storage bucket" (format: `project-id.appspot.com`)

## Step 3: Configure Environment (1 minute)

```bash
# Copy example environment file
cp .env.example .env
```

Edit `.env` and add your values:

```env
SECRET_KEY=your-random-secret-key-change-this
FLASK_ENV=development
FIREBASE_CREDENTIALS_PATH=firebase-credentials.json
FIREBASE_STORAGE_BUCKET=your-project-id.appspot.com
```

**Generate a secret key:**
```bash
# Windows PowerShell:
python -c "import secrets; print(secrets.token_hex(32))"
```

## Step 4: Test Firebase Connection (1 minute)

```bash
python scripts/test_firebase.py
```

You should see: ✅ All tests passed!

## Step 5: Initialize Firestore (1 minute)

```bash
python scripts/init_firestore.py
```

When prompted, create your admin account:
- Enter admin email
- Enter password (min 6 characters)
- Enter username

## Step 6: Run the Application!

```bash
python app.py
```

Open your browser and go to: **http://localhost:5000**

## First Login

1. Login with your admin credentials
2. You'll see the admin dashboard
3. Click "Upload PDF" to add content
4. Or manually create modules

## Creating Student Accounts

Students can register at: http://localhost:5000/auth/register

## Quick Tips

### Uploading Content

1. Login as admin
2. Go to Admin > Upload PDF
3. Upload a Grade 9 math PDF
4. The system automatically:
   - Extracts content
   - Creates modules
   - Creates lessons
   - Generates quizzes
   - Creates pre/post tests

### Switching Between Student and Admin Views

Create a second account or:
1. Open Firestore in Firebase Console
2. Find your user in `users` collection
3. Change `role` field between `student` and `admin`

### Viewing Logs

Check the terminal where `python app.py` is running for logs.

## Troubleshooting

### "Failed to initialize Firebase"
- Check `firebase-credentials.json` is in project root
- Verify `.env` file has correct path
- Ensure JSON file is valid

### "Permission denied" errors
- Update Firestore security rules (see `firebase_setup.md`)
- Make sure you're logged in
- Check user role in Firestore

### "Module not found" errors
- Make sure virtual environment is activated
- Run `pip install -r requirements.txt` again

### Port 5000 already in use
Change port in `app.py`:
```python
app.run(host='0.0.0.0', port=5001, debug=True)  # Changed to 5001
```

## Next Steps

1. **Read the full docs**: Check `README.md` for detailed information
2. **Configure Firebase rules**: See `firebase_setup.md` for security rules
3. **Upload content**: Add your mathematics PDFs
4. **Customize**: Modify config.py for XP/coin values
5. **Deploy**: See deployment section in README.md

## Common Tasks

### Create More Admins
```bash
python scripts/init_firestore.py
# Choose "y" when asked to create admin user
```

### Reset Everything
1. Go to Firebase Console > Firestore Database
2. Delete all collections
3. Run initialization scripts again

### View Database
Go to Firebase Console > Firestore Database to see all data in real-time

### Check Uploads
Go to Firebase Console > Storage to see uploaded PDFs

## Getting Help

- Check `README.md` for detailed documentation
- Review `firebase_setup.md` for Firebase-specific issues
- Check Flask logs in terminal
- Review Firebase Console for errors

## Success Checklist

- [ ] Dependencies installed
- [ ] Firebase project created
- [ ] Firestore, Auth, and Storage enabled
- [ ] Credentials file downloaded
- [ ] `.env` file configured
- [ ] Firebase connection test passed
- [ ] Admin account created
- [ ] Application running on localhost:5000
- [ ] Successfully logged in

**Congratulations! 🎉 You're ready to use NoveMath LMS!**

---

**Need more help?** See the full documentation in `README.md` and `firebase_setup.md`
