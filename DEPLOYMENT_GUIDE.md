# NoveMath Deployment Guide

## Quick Start

Follow these steps to deploy the transformed NoveMath system with the new rank system, badges, and streak tracking.

---

## 1. Deploy Firestore Security Rules

The new security rules prevent students from manually editing XP, streaks, badges, and scores.

```bash
# From project root
firebase deploy --only firestore:rules
```

**Verify:** Check Firebase Console → Firestore → Rules tab to confirm rules are active.

---

## 2. Existing User Migration (Optional)

If you have existing users in the database, you may want to migrate their data to include new fields.

### Option A: Manual Update via Firebase Console

For each existing user document in the `users` collection, add:
- `rank`: Calculate from XP or set to "Beginner"
- `longest_streak`: Set to current `streak` value
- `last_activity_date`: Set to `null` or last_login date

### Option B: Migration Script

Create a migration script (example):

```python
# scripts/migrate_users.py
from services.firestore import firestore_service
from utils.helpers import calculate_rank

def migrate_users():
    users = firestore_service.get_all_students()
    
    for user in users:
        user_id = user['id']
        xp = user.get('xp', 0)
        
        update_data = {
            'rank': calculate_rank(xp),
            'longest_streak': user.get('streak', 0),
            'last_activity_date': None
        }
        
        # Remove coins field if it exists
        user_ref = firestore_service.db.collection('users').document(user_id)
        user_ref.update(update_data)
        
        print(f"Migrated user: {user.get('username')}")

if __name__ == '__main__':
    migrate_users()
```

Run:
```bash
python scripts/migrate_users.py
```

---

## 3. Test Key Features

### Create Test Account
```bash
# Run the app
python app.py

# In browser: http://localhost:5000
# Register a new test account
# Verify OTP is sent (check console logs)
# Complete OTP verification
```

### Test Rank System
1. Log in as test user
2. Complete a knowledge check (awards 25 XP)
3. Check dashboard shows "Beginner" rank (0-49 XP)
4. Complete another KC (50 XP total)
5. Verify rank changes to "Learner"

### Test Streak System
1. Complete a learning activity today
2. Check streak = 1
3. Complete another activity today
4. Verify streak still = 1 (not 2)
5. Next day, complete an activity
6. Verify streak = 2

### Test Badge System
1. Complete first KC → Awards "Knowledge Seeker" badge
2. Score 100% on KC → Awards "Perfect Knowledge" badge
3. Get 50 XP → Awards "XP Starter" badge
4. Check dashboard shows badges with icons

### Test Security
1. Try to manually edit XP in Firebase Console
2. Verify client update is rejected by security rules
3. Complete KC from app
4. Verify XP increases (server-side update allowed)

---

## 4. Deploy to Production

### Railway Deployment (if using Railway)

```bash
# Commit all changes
git add .
git commit -m "Implement Grade 9, rank system, badges, and streaks"

# Push to main branch
git push origin main

# Railway auto-deploys from main branch
```

### Manual Deployment

```bash
# Set production environment variables
export FLASK_ENV=production
export SECRET_KEY=your-secure-secret-key
export FIREBASE_CREDENTIALS_PATH=/path/to/prod-credentials.json

# Run with gunicorn
gunicorn -w 4 -b 0.0.0.0:8080 app:app
```

---

## 5. Post-Deployment Verification

### Check Firebase Console

1. **Firestore Rules:**
   - Navigate to Firestore → Rules
   - Verify rules are deployed
   - Check "Simulator" tab to test rules

2. **Firestore Data:**
   - Check `users` collection has new fields
   - Check `badges` collection is being populated
   - Check `learning_activities` collection is tracking

3. **Authentication:**
   - Verify new registrations work
   - Check OTP flow is working
   - Test login with OTP

### Monitor Application Logs

```bash
# Check for errors
tail -f logs/app.log

# Or in Railway
railway logs
```

### Test User Flows

- [ ] Register new account with OTP
- [ ] Login with OTP
- [ ] View dashboard (shows rank, XP, streak, badges)
- [ ] Complete pre-test (awards badges)
- [ ] Complete lesson KC (awards XP and badges)
- [ ] Check leaderboard (shows ranks, no coins)
- [ ] Complete post-test (awards badges)
- [ ] Return next day (streak increments)

---

## 6. Known Issues & Solutions

### Issue: OTP emails not sending

**Solution:** 
- In production, integrate real email service (SendGrid, AWS SES, etc.)
- Update `send_otp_email()` in `auth/routes.py`

```python
# Example with SendGrid
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail

def send_otp_email(email, otp):
    message = Mail(
        from_email='noreply@novemath.com',
        to_emails=email,
        subject='Your NoveMath Verification Code',
        html_content=f'<strong>Your code is: {otp}</strong>'
    )
    
    try:
        sg = SendGridAPIClient(os.environ.get('SENDGRID_API_KEY'))
        sg.send(message)
        # Store OTP...
        return True
    except Exception as e:
        print(f"Error sending email: {e}")
        return False
```

### Issue: Rank not updating after XP change

**Solution:**
- Ranks are calculated dynamically from XP
- No need to update `rank` field manually
- Dashboard calls `calculate_rank(user.xp)` on each load

### Issue: Streak broke despite daily activity

**Solution:**
- Check server timezone matches expected timezone
- Verify `last_activity_date` is stored as ISO date string
- Ensure activities are recorded via `record_learning_activity()`

### Issue: Badges awarded multiple times

**Solution:**
- Check `has_badge()` is called before awarding
- Verify `badge_type` matches exactly in both check and award
- Check Firestore for duplicate badge documents

---

## 7. Maintenance Tasks

### Weekly:
- Monitor Firebase usage (should be well within free tier)
- Check for any security rule violations in logs
- Review badge awarding patterns

### Monthly:
- Back up Firestore data
- Review and update badge thresholds if needed
- Check for inactive users (long broken streaks)

### As Needed:
- Add new badges for special events
- Adjust XP rewards in `config.py`
- Update rank thresholds if curriculum changes

---

## 8. Rollback Plan

If issues occur in production:

### Quick Rollback:
```bash
git revert HEAD
git push origin main
```

### Restore Previous Firestore Rules:
```bash
firebase deploy --only firestore:rules --config firebase-backup.json
```

### Database Rollback:
- Firebase Firestore has automatic daily backups
- Restore from Firebase Console → Firestore → Backups

---

## 9. Success Metrics

After deployment, monitor these metrics:

- **User Engagement:**
  - Daily active users
  - Average streak length
  - Badge acquisition rate

- **System Health:**
  - Firebase read/write operations
  - API response times
  - Error rates

- **Feature Adoption:**
  - % of users earning badges
  - % of users reaching each rank
  - Average time to reach Math Master

---

## 10. Support Resources

- **Firebase Console:** https://console.firebase.google.com
- **Railway Dashboard:** https://railway.app
- **Implementation Summary:** See `IMPLEMENTATION_SUMMARY.md`
- **Firestore Rules:** See `firestore.rules`

---

## Quick Command Reference

```bash
# Start development server
python app.py

# Deploy Firestore rules
firebase deploy --only firestore:rules

# Check Firebase logs
firebase functions:log

# Run tests (if implemented)
pytest tests/

# Backup Firestore
gcloud firestore export gs://[BUCKET_NAME]

# View Railway logs
railway logs --tail
```

---

**Ready to Deploy!** 🚀

Follow steps 1-5 in order for smooth deployment. Test thoroughly in development before deploying to production.
