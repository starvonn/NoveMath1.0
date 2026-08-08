# Firebase Firestore Indexes Required

Your NoveMath LMS requires **2 composite indexes** to work properly. Follow the instructions below to create them.

---

## Index 1: Users Collection (for Leaderboard & Rankings)

**Purpose:** Enables leaderboard queries and user ranking calculations.

**Collection:** `users`

**Fields to index:**
1. `role` - Ascending
2. `xp` - Descending

### Quick Create Link:
Click this link to auto-create the index:
```
https://console.firebase.google.com/v1/r/project/novemath/firestore/indexes?create_composite=CkZwcm9qZWN0cy9ub3ZlbWF0aC9kYXRhYmFzZXMvKGRlZmF1bHQpL2NvbGxlY3Rpb25Hcm91cHMvdXNlcnMvaW5kZXhlcy9fEAEaCAoEcm9sZRABGgYKAnhwEAEaDAoIX19uYW1lX18QAQ
```

### Manual Creation Steps:
1. Go to [Firebase Console](https://console.firebase.google.com/)
2. Select your project: **novemath**
3. Go to **Firestore Database** → **Indexes** tab
4. Click **Create Index**
5. Set:
   - Collection ID: `users`
   - Field 1: `role` (Ascending)
   - Field 2: `xp` (Descending)
6. Click **Create**

---

## Index 2: KC Attempts Collection (for Knowledge Check History)

**Purpose:** Enables fetching user's previous knowledge check attempts.

**Collection:** `kc_attempts`

**Fields to index:**
1. `kc_id` - Ascending
2. `user_id` - Ascending
3. `completed_at` - Descending

### Quick Create Link:
Click this link to auto-create the index:
```
https://console.firebase.google.com/v1/r/project/novemath/firestore/indexes?create_composite=Ckxwcm9qZWN0cy9ub3ZlbWF0aC9kYXRhYmFzZXMvKGRlZmF1bHQpL2NvbGxlY3Rpb25Hcm91cHMva2NfYXR0ZW1wdHMvaW5kZXhlcy9fEAEaCQoFa2NfaWQQARoLCgd1c2VyX2lkEAEaEAoMY29tcGxldGVkX2F0EAIaDAoIX19uYW1lX18QAg
```

### Manual Creation Steps:
1. Go to [Firebase Console](https://console.firebase.google.com/)
2. Select your project: **novemath**
3. Go to **Firestore Database** → **Indexes** tab
4. Click **Create Index**
5. Set:
   - Collection ID: `kc_attempts`
   - Field 1: `kc_id` (Ascending)
   - Field 2: `user_id` (Ascending)
   - Field 3: `completed_at` (Descending)
6. Click **Create**

---

## How to Know When Indexes Are Ready

After creating indexes:
- **Status will show "Building"** - This can take a few minutes
- **When ready, status changes to "Enabled"**
- Once both indexes show "Enabled", restart your Flask app

---

## Testing After Index Creation

1. **Restart your Flask app:**
   ```bash
   python app.py
   ```

2. **Test these pages:**
   - ✅ Dashboard (uses user ranking)
   - ✅ Leaderboard page (`/leaderboard`)
   - ✅ Knowledge check page (`/quizzes/knowledge-check/<kc_id>`)
   - ✅ Progress page (`/progress`)
   - ✅ Badges page (`/badges`)

3. **All pages should load without errors!**

---

## Common Issues

### "Index is still building"
- **Solution:** Wait 2-5 minutes and refresh the page

### "The query requires an index" error persists
- **Solution:** 
  1. Check Firebase Console → Firestore → Indexes
  2. Verify both indexes show "Enabled" status
  3. Restart Flask app completely
  4. Clear browser cache

### Can't access Firebase Console
- **Solution:** Make sure you're logged in with the Google account that owns the `novemath` Firebase project

---

## Quick Links

- [Firebase Console](https://console.firebase.google.com/)
- [Your Project: novemath](https://console.firebase.google.com/project/novemath)
- [Firestore Indexes](https://console.firebase.google.com/project/novemath/firestore/indexes)

---

**Note:** These indexes are **required** for the app to work. Without them, you'll see errors when accessing leaderboard, dashboard ranking, and knowledge check pages.
