# Firebase Firestore Indexes Required

## Current Required Indexes

### 1. Users Collection - Leaderboard
**Collection**: `users`  
**Fields**:
- `role` (Ascending)
- `xp` (Descending)

**Quick Create Link**: Already documented in `FIREBASE_INDEXES_REQUIRED.md`

### 2. KC Attempts Collection - User History
**Collection**: `kc_attempts`  
**Fields**:
- `kc_id` (Ascending)
- `user_id` (Ascending)  
- `completed_at` (Descending)

**Quick Create Link**: Already documented in `FIREBASE_INDEXES_REQUIRED.md`

## ✅ Simplified Queries (No Index Needed)

The following queries have been **simplified** to avoid needing complex indexes:

### Pre-Test Attempts
- **Query**: `user_id == X AND test_id == Y`
- **No order_by needed** - just checks if attempt exists
- **Status**: ✅ No index required (composite on 2 fields is automatic)

### Post-Test Attempts  
- **Query**: `user_id == X AND test_id == Y`
- **No order_by needed** - just checks if attempt exists
- **Status**: ✅ No index required (composite on 2 fields is automatic)

## How to Create Required Indexes

### Option 1: Use Quick Links (Easiest)
1. Open `FIREBASE_INDEXES_REQUIRED.md`
2. Click the quick create links
3. Click "Create Index" button
4. Wait 1-2 minutes for index to build

### Option 2: Manual Creation
1. Go to [Firebase Console](https://console.firebase.google.com/)
2. Select your project: **novemath**
3. Go to **Firestore Database** → **Indexes** tab
4. Click **Create Index**
5. Enter the collection and fields as shown above
6. Click **Create**

## Index Status Check

You can verify indexes are ready:
1. Go to Firebase Console → Firestore → Indexes
2. Look for status:
   - 🟢 **Enabled** = Ready to use
   - 🟡 **Building** = Wait a few minutes
   - 🔴 **Error** = Check field names

## Testing Without Indexes

If you want to test immediately without waiting for indexes:
1. The pre-test/post-test check will work (simplified query)
2. The leaderboard might be slow without index
3. KC history might be slow without index

## Why We Simplified the Queries

**Original query** (needed index):
```python
.where('user_id', '==', user_id)
.where('test_id', '==', test_id)
.order_by('completed_at', 'DESC')  # ← This requires index!
```

**New query** (no index needed):
```python
.where('user_id', '==', user_id)
.where('test_id', '==', test_id)
.limit(1)  # ← Just check if exists
```

Since we only need to know **IF** the user took the test (not the full history), we don't need to order by date. This removes the index requirement.

## Performance Impact

**Before**: Needed 4+ indexes  
**After**: Only need 2 indexes (users leaderboard + KC attempts)

**Speed**: Virtually no difference for our use case since we only check existence, not full history.

## Summary

✅ **Working now**:
- Pre-test requirement check
- Post-test unlock check
- Lesson access control
- Progress tracking

⚠️ **Needs indexes** (create when ready):
- Leaderboard ranking (users collection)
- KC attempt history (kc_attempts collection)

Both can be created using the links in `FIREBASE_INDEXES_REQUIRED.md`.
