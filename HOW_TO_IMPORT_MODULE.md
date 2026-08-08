# 📚 How to Import the Quadratic Equations Module

This guide explains how to import the complete Grade 9 Quadratic Equations module into your NoveMath LMS.

---

## ✅ Prerequisites

Before running the import script, make sure you have:

1. **Firebase Setup Complete**
   - ✅ Firestore Database enabled
   - ✅ Firebase Authentication enabled
   - ✅ Credentials file downloaded (`firebase-credentials.json`)
   - ✅ `.env` file configured

2. **Python Environment Ready**
   ```bash
   # Activate virtual environment
   .venv\Scripts\activate
   
   # Install dependencies (if not already done)
   pip install -r requirements.txt
   ```

3. **Test Firebase Connection**
   ```bash
   python scripts\test_firebase.py
   ```
   You should see: ✅ All tests passed!

---

## 🚀 Import the Module

### Step 1: Run the Import Script

```bash
python scripts\import_quadratic_module.py
```

### Step 2: Watch the Progress

You'll see output like this:

```
======================================================================
  IMPORTING GRADE 9 QUADRATIC EQUATIONS MODULE
======================================================================

[1/6] Creating Module...
      ✓ Module created: abc123def456

[2/6] Creating Lessons...
      ✓ Created 4 lessons

[3/6] Creating Lesson Parts...
      ✓ Lesson 1: 2 parts
      ✓ Lesson 2: 3 parts
      ✓ Lesson 3: 3 parts
      ✓ Lesson 4: 4 parts
      ✓ Total parts created: 12

[4/6] Creating Knowledge Checks...
      ✓ Created 4 knowledge checks

[5/6] Creating Pre-Test...
      ✓ Pre-test created: test789xyz

[6/6] Creating Post-Test...
      ✓ Post-test created: test456abc

======================================================================
  ✅ MODULE IMPORTED SUCCESSFULLY!
======================================================================

  Module ID:       abc123def456
  Total Lessons:   4
  Total Parts:     12
  Knowledge Checks: 4
  Pre-Test ID:     test789xyz
  Post-Test ID:    test456abc

  Students can now access this module in the LMS!
======================================================================
```

### Step 3: Verify in Firebase Console

1. Go to: https://console.firebase.google.com/
2. Select your "novemath" project
3. Navigate to: **Firestore Database**
4. Check these collections:
   - ✅ `modules` - Should have 1 document
   - ✅ `lessons` - Should have 4 documents
   - ✅ `lesson_parts` - Should have 12 documents
   - ✅ `knowledge_checks` - Should have 4 documents
   - ✅ `pretests` - Should have 1 document
   - ✅ `posttests` - Should have 1 document

---

## 📖 What Gets Created

### Module
- **Title:** Solving Quadratic Equations
- **Grade:** 9
- **Subject:** Mathematics
- **Duration:** 8 hours
- **XP Reward:** 200 XP

### Lessons (4 Total)

**Lesson 1: Introduction to Quadratic Equations** (60 min)
- Part 1: What is a Quadratic Equation?
- Part 2: Identifying Quadratic Equations

**Lesson 2: Solving by Extracting Square Roots** (90 min)
- Part 1: Review of Square Roots
- Part 2: Properties of x² = k
- Part 3: Solving Examples

**Lesson 3: Solving by Factoring** (90 min)
- Part 1: Review of Factoring
- Part 2: Zero Product Property
- Part 3: Solving by Factoring

**Lesson 4: Completing the Square & Quadratic Formula** (120 min)
- Part 1: Perfect Square Trinomials
- Part 2: Completing the Square
- Part 3: The Quadratic Formula
- Part 4: Choosing the Best Method

### Knowledge Checks
- 4 knowledge checks (2-3 questions each)
- One after each lesson
- 60% passing score

### Tests
- **Pre-Test:** 30 questions (same as PDF)
- **Post-Test:** 30 questions (identical to pre-test)
- Both have 60-minute time limit

---

## 🎓 Accessing the Module

### As Admin:
1. Login to: http://localhost:5000
2. Go to: **Admin Dashboard**
3. View: **Modules** section
4. See: Solving Quadratic Equations module

### As Student:
1. Register/Login
2. Go to: **Dashboard**
3. Click: **Browse Modules**
4. Start: **Solving Quadratic Equations**
5. Take: **Pre-Test** (optional)
6. Complete: **Lessons** sequentially
7. Take: **Knowledge Checks** after each lesson
8. Take: **Post-Test** when module complete

---

## 🐛 Troubleshooting

### Error: "Failed to initialize Firebase"
**Solution:**
- Check `.env` file has `FIREBASE_CREDENTIALS_PATH=firebase-credentials.json`
- Verify `firebase-credentials.json` exists in project root
- Run `python scripts\test_firebase.py` to diagnose

### Error: "Permission denied"
**Solution:**
- Make sure Firestore security rules are set (see `firebase_setup.md`)
- Or temporarily use test mode rules (WARNING: Not for production!)

### Error: "Module already exists"
**Solution:**
- The module might already be imported
- Check Firebase Console > Firestore Database > `modules` collection
- Delete existing module if you want to re-import

### Script runs but nothing appears
**Solution:**
- Check Firebase Console > Firestore Database
- Look for error messages in terminal output
- Verify indexes are created (see `firebase_setup.md`)

---

## 🔄 Re-importing the Module

If you need to re-import (e.g., after making content changes):

1. **Delete Existing Data** (Firebase Console):
   - Go to `modules` collection
   - Delete the "Solving Quadratic Equations" document
   - This will NOT automatically delete associated lessons/parts
   - You may need to manually delete lessons, parts, KCs, and tests

2. **Or Use a Different Module ID:**
   - Modify the script to check for existing modules
   - Skip if already exists

3. **Run Import Again:**
   ```bash
   python scripts\import_quadratic_module.py
   ```

---

## 📝 Next Steps

After successful import:

1. ✅ **Test as Student:**
   - Create a student account
   - Navigate through lessons
   - Take knowledge checks
   - Verify XP/coins are awarded

2. ✅ **Test as Admin:**
   - View module analytics
   - Check student progress
   - Review test results

3. ✅ **Add More Content:**
   - Use this script as a template
   - Create more modules from other PDFs
   - Build a complete Grade 9 math curriculum!

---

## 💡 Tips

- **Backup Firebase:** Export Firestore data before making major changes
- **Test First:** Try in a test Firebase project before production
- **Monitor Costs:** Check Firebase usage in console (should be well within free tier)
- **Add Images:** Enhance lesson content with diagrams and illustrations
- **Customize XP:** Adjust XP/coin rewards in the script before importing

---

## 📧 Need Help?

If you encounter issues:
1. Check error messages carefully
2. Review `firebase_setup.md` for Firebase configuration
3. Run `python scripts\test_firebase.py` for diagnostics
4. Check Firebase Console logs

---

**Happy Teaching! 🎉📚**

The complete Quadratic Equations module is ready for your students!
