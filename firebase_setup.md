# Firebase Setup Guide for NoveMath LMS

This guide will help you set up Firebase for the NoveMath LMS project.

## Step 1: Create a Firebase Project

1. Go to [Firebase Console](https://console.firebase.google.com/)
2. Click "Add project"
3. Enter project name: `novemath-lms` (or your preferred name)
4. Disable Google Analytics (optional)
5. Click "Create project"

## Step 2: Enable Firestore Database

1. In your Firebase project, go to **Build** > **Firestore Database**
2. Click "Create database"
3. Choose "Start in production mode" (we'll set rules later)
4. Select your preferred location (e.g., `us-central` or closest to your users)
5. Click "Enable"

### Firestore Security Rules

After creating the database, go to the **Rules** tab and update with:

```javascript
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    // Users collection - users can read their own data
    match /users/{userId} {
      allow read: if request.auth != null && request.auth.uid == userId;
      allow write: if request.auth != null && request.auth.uid == userId;
      allow read, write: if request.auth != null && 
                         get(/databases/$(database)/documents/users/$(request.auth.uid)).data.role == 'admin';
    }
    
    // Modules - students can read, admins can write
    match /modules/{moduleId} {
      allow read: if request.auth != null;
      allow write: if request.auth != null && 
                    get(/databases/$(database)/documents/users/$(request.auth.uid)).data.role == 'admin';
    }
    
    // Lessons - students can read, admins can write
    match /lessons/{lessonId} {
      allow read: if request.auth != null;
      allow write: if request.auth != null && 
                    get(/databases/$(database)/documents/users/$(request.auth.uid)).data.role == 'admin';
    }
    
    // Lesson parts - students can read, admins can write
    match /lesson_parts/{partId} {
      allow read: if request.auth != null;
      allow write: if request.auth != null && 
                    get(/databases/$(database)/documents/users/$(request.auth.uid)).data.role == 'admin';
    }
    
    // Knowledge checks - students can read, admins can write
    match /knowledge_checks/{kcId} {
      allow read: if request.auth != null;
      allow write: if request.auth != null && 
                    get(/databases/$(database)/documents/users/$(request.auth.uid)).data.role == 'admin';
    }
    
    // Knowledge check answers - users can read/write their own
    match /knowledge_check_answers/{answerId} {
      allow read: if request.auth != null && resource.data.user_id == request.auth.uid;
      allow create: if request.auth != null && request.resource.data.user_id == request.auth.uid;
      allow read, write: if request.auth != null && 
                         get(/databases/$(database)/documents/users/$(request.auth.uid)).data.role == 'admin';
    }
    
    // Pre-tests - students can read, admins can write
    match /pretests/{testId} {
      allow read: if request.auth != null;
      allow write: if request.auth != null && 
                    get(/databases/$(database)/documents/users/$(request.auth.uid)).data.role == 'admin';
    }
    
    // Pre-test answers - users can read/write their own
    match /pretest_answers/{answerId} {
      allow read: if request.auth != null && resource.data.user_id == request.auth.uid;
      allow create: if request.auth != null && request.resource.data.user_id == request.auth.uid;
      allow read, write: if request.auth != null && 
                         get(/databases/$(database)/documents/users/$(request.auth.uid)).data.role == 'admin';
    }
    
    // Post-tests - students can read, admins can write
    match /posttests/{testId} {
      allow read: if request.auth != null;
      allow write: if request.auth != null && 
                    get(/databases/$(database)/documents/users/$(request.auth.uid)).data.role == 'admin';
    }
    
    // Post-test answers - users can read/write their own
    match /posttest_answers/{answerId} {
      allow read: if request.auth != null && resource.data.user_id == request.auth.uid;
      allow create: if request.auth != null && request.resource.data.user_id == request.auth.uid;
      allow read, write: if request.auth != null && 
                         get(/databases/$(database)/documents/users/$(request.auth.uid)).data.role == 'admin';
    }
    
    // Progress - users can read/write their own
    match /progress/{userId} {
      allow read: if request.auth != null && request.auth.uid == userId;
      allow write: if request.auth != null && request.auth.uid == userId;
      allow read: if request.auth != null && 
                   get(/databases/$(database)/documents/users/$(request.auth.uid)).data.role == 'admin';
    }
    
    // Badges - users can read their own, admins can write
    match /badges/{badgeId} {
      allow read: if request.auth != null && resource.data.user_id == request.auth.uid;
      allow write: if request.auth != null && 
                    get(/databases/$(database)/documents/users/$(request.auth.uid)).data.role == 'admin';
    }
    
    // Announcements - everyone can read, admins can write
    match /announcements/{announcementId} {
      allow read: if request.auth != null;
      allow write: if request.auth != null && 
                    get(/databases/$(database)/documents/users/$(request.auth.uid)).data.role == 'admin';
    }
    
    // Daily challenges - everyone can read, admins can write
    match /daily_challenges/{challengeId} {
      allow read: if request.auth != null;
      allow write: if request.auth != null && 
                    get(/databases/$(database)/documents/users/$(request.auth.uid)).data.role == 'admin';
    }
    
    // Weekly challenges - everyone can read, admins can write
    match /weekly_challenges/{challengeId} {
      allow read: if request.auth != null;
      allow write: if request.auth != null && 
                    get(/databases/$(database)/documents/users/$(request.auth.uid)).data.role == 'admin';
    }
  }
}
```

## Step 3: Enable Firebase Authentication

1. Go to **Build** > **Authentication**
2. Click "Get started"
3. Click on **Sign-in method** tab
4. Enable **Email/Password** provider
5. Click "Save"

## Step 4: Enable Firebase Storage

1. Go to **Build** > **Storage**
2. Click "Get started"
3. Choose "Start in production mode"
4. Select your preferred location
5. Click "Done"

### Storage Security Rules

Go to the **Rules** tab and update with:

```javascript
rules_version = '2';
service firebase.storage {
  match /b/{bucket}/o {
    // PDF uploads - only admins can write
    match /uploads/{allPaths=**} {
      allow read: if request.auth != null;
      allow write: if request.auth != null && 
                    firestore.get(/databases/(default)/documents/users/$(request.auth.uid)).data.role == 'admin';
    }
    
    // Profile images - users can upload their own
    match /profiles/{userId}/{allPaths=**} {
      allow read: if request.auth != null;
      allow write: if request.auth != null && request.auth.uid == userId;
    }
  }
}
```

## Step 5: Get Service Account Credentials

1. In Firebase Console, click the gear icon ⚙️ next to "Project Overview"
2. Select **Project settings**
3. Go to **Service accounts** tab
4. Click **Generate new private key**
5. Click **Generate key** (a JSON file will be downloaded)
6. Rename the file to `firebase-credentials.json`
7. Move it to your NoveMath project root directory
8. **IMPORTANT**: Never commit this file to Git (it's already in .gitignore)

## Step 6: Get Storage Bucket Name

1. In Project Settings > General tab
2. Scroll down to "Your apps" section
3. Look for your **Storage bucket** (format: `project-id.appspot.com`)
4. Copy this value

## Step 7: Configure Environment Variables

1. Open the `.env` file in your project root
2. Update with your Firebase configuration:

```env
SECRET_KEY=your-random-secret-key-here
FLASK_ENV=development
FIREBASE_CREDENTIALS_PATH=firebase-credentials.json
FIREBASE_STORAGE_BUCKET=your-project-id.appspot.com
```

Replace `your-project-id.appspot.com` with your actual storage bucket name.

## Step 8: Create Firestore Indexes

Some queries require composite indexes. Create them in Firestore:

1. Go to **Firestore Database** > **Indexes** tab
2. Click "Add index"

### Required Indexes:

**Users Leaderboard Index:**
- Collection ID: `users`
- Fields to index:
  - `role` (Ascending)
  - `xp` (Descending)
- Query scopes: Collection

**Knowledge Check Answers Index:**
- Collection ID: `knowledge_check_answers`
- Fields to index:
  - `user_id` (Ascending)
  - `knowledge_check_id` (Ascending)
- Query scopes: Collection

**Lesson Parts by Lesson Index:**
- Collection ID: `lesson_parts`
- Fields to index:
  - `lesson_id` (Ascending)
  - `order` (Ascending)
- Query scopes: Collection

**Lessons by Module Index:**
- Collection ID: `lessons`
- Fields to index:
  - `module_id` (Ascending)
  - `order` (Ascending)
- Query scopes: Collection

## Step 9: Initialize Firestore Collections

You can either:

**Option A: Let the app create collections automatically** (recommended)
- Collections will be created when the first document is added

**Option B: Manually create collections** (optional)
1. Go to Firestore Database
2. Click "Start collection"
3. Create these collections:
   - `users`
   - `modules`
   - `lessons`
   - `lesson_parts`
   - `knowledge_checks`
   - `knowledge_check_answers`
   - `pretests`
   - `pretest_answers`
   - `posttests`
   - `posttest_answers`
   - `progress`
   - `badges`
   - `announcements`
   - `daily_challenges`
   - `weekly_challenges`

## Step 10: Create Your First Admin User

1. Start your Flask application:
   ```bash
   python app.py
   ```

2. Go to `http://localhost:5000` and register a new account

3. After registering, go to Firebase Console > Firestore Database

4. Find your user in the `users` collection

5. Click on the user document

6. Click "Edit" (pencil icon)

7. Change the `role` field from `student` to `admin`

8. Click "Update"

9. Now you can log in with admin privileges!

## Verification Checklist

- [ ] Firebase project created
- [ ] Firestore Database enabled with security rules
- [ ] Firebase Authentication enabled (Email/Password)
- [ ] Firebase Storage enabled with security rules
- [ ] Service account credentials downloaded
- [ ] Storage bucket name copied
- [ ] `.env` file configured
- [ ] Composite indexes created
- [ ] Admin user created

## Troubleshooting

### Error: "Failed to initialize Firebase"
- Check that `firebase-credentials.json` exists in project root
- Verify the path in `.env` matches the filename
- Ensure the JSON file is valid

### Error: "Permission denied"
- Check Firestore security rules are properly configured
- Verify user is authenticated
- For admin operations, ensure user role is set to 'admin'

### Error: "Storage bucket not found"
- Verify `FIREBASE_STORAGE_BUCKET` in `.env` is correct
- Ensure Firebase Storage is enabled in Firebase Console

### Error: "Index not found"
- Create the required composite indexes in Firestore Console
- Wait a few minutes for indexes to build

## Next Steps

After completing Firebase setup:
1. Test authentication by registering and logging in
2. Test admin access by logging in with your admin account
3. Upload a PDF document to test content generation
4. Explore the dashboard and features

## Security Best Practices

1. **Never commit** `firebase-credentials.json` to version control
2. **Rotate credentials** regularly in production
3. **Use environment variables** for all sensitive configuration
4. **Enable App Check** for production deployment (optional but recommended)
5. **Monitor usage** in Firebase Console to detect unusual activity
6. **Set up billing alerts** to avoid unexpected charges

## Production Considerations

When deploying to production (Railway):

1. Add `firebase-credentials.json` content as an environment variable
2. Update security rules for production traffic
3. Enable Firebase App Check
4. Set up monitoring and logging
5. Configure CORS properly
6. Use HTTPS only
7. Set appropriate rate limits

## Support

If you encounter issues:
- Check [Firebase Documentation](https://firebase.google.com/docs)
- Review [Firestore Quickstart](https://firebase.google.com/docs/firestore/quickstart)
- Check Firebase Console logs
