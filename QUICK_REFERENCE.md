# NoveMath Quick Reference Card

## 🎯 What Changed

| Feature | Before | After |
|---------|--------|-------|
| **Grade Level** | Grade 7-9 | Grade 9 only |
| **Login** | Password only | Password + OTP |
| **Rewards** | XP + Coins | XP only |
| **Progression** | 20 Levels | 4 Ranks |
| **Streaks** | Tracked but not functional | Fully functional daily tracking |
| **Badges** | ~9 badges | 30+ badges |
| **Security** | Basic | Comprehensive Firestore rules |
| **Dashboard** | XP, Coins, Level, Streak | XP, Rank, Streak, Badges |

---

## 🏆 New Rank System

| Rank | XP Range | Icon | Description |
|------|----------|------|-------------|
| **Beginner** | 0-49 | 🌱 | Just starting your math journey |
| **Learner** | 50-99 | 📚 | Making progress in mathematics |
| **Achiever** | 100-149 | 🎯 | Achieving excellence in math |
| **Math Master** | 150+ | 👑 | Mastered all mathematical concepts |

---

## ⚡ XP Rewards

| Activity | XP Earned |
|----------|-----------|
| Lesson Completion | 50 XP |
| Knowledge Check (pass) | 25 XP |
| Module Complete | 200 XP |
| Perfect KC (100%) | 50 XP bonus |
| Perfect Post-test | 300 XP bonus |

---

## 🔥 Streak System

- **Counts:** One activity per day
- **Increments:** Consecutive days only
- **Resets:** After missing a day
- **Tracked:** `last_activity_date` field
- **Best:** Saved in `longest_streak`

**Learning Activities:**
- ✓ Knowledge check completion
- ✓ Pre-test completion
- ✓ Post-test completion

---

## 🏅 Badge Categories (30+ Total)

### Speed & Completion
- ⚡ Speed Runner
- 🚀 Lightning Master

### Tests
- 📝 Pre-test badges (3)
- ✅ Post-test badges (3)

### Knowledge Checks
- 🎓 KC badges (4)

### Course Progress
- 🌱 First lesson
- 📚 All lessons
- 🎉 Course completion (2)

### Streaks
- 🔥 3, 7, 14, 30, 100 day badges

### Mastery
- 📖 Rank achievements (3)
- 💎 XP milestones (3)

---

## 🔒 Security Rules

### Students CAN:
- ✅ Read own user data
- ✅ Update profile (username, image)
- ✅ Create test attempts
- ✅ Read modules and lessons

### Students CANNOT:
- ❌ Edit XP
- ❌ Edit streak
- ❌ Create badges
- ❌ Edit test scores
- ❌ Modify other users

### Server CAN:
- ✅ Award XP
- ✅ Update streaks
- ✅ Award badges
- ✅ Save test attempts
- ✅ Update progress

---

## 📊 Dashboard Stats

### 4 Stat Cards:
1. **Total XP** - Lightning icon
2. **Current Rank** - Rank-specific icon
3. **Day Streak** - Fire icon
4. **Badges Earned** - Award icon

### Progress Section:
- Current rank display
- Progress bar to next rank
- XP needed for advancement

### Widgets:
- Top 3 leaderboard
- 6 recent badges
- Daily challenge
- Announcements

---

## 🏆 Leaderboard

### Columns:
1. **Rank Position** - #1, #2, #3...
2. **Student** - Name & avatar
3. **Rank Tier** - Beginner/Learner/etc.
4. **XP** - Total XP earned
5. **Streak** - Current streak

### Sorting:
- By XP (descending)
- Top 10 displayed

---

## 📁 Key Files

### Configuration:
- `config.py` - XP rewards, rank thresholds

### Backend Services:
- `services/firestore.py` - Database operations
- `services/firebase_auth.py` - Authentication
- `utils/helpers.py` - Rank & badge functions

### Routes:
- `auth/routes.py` - Login with OTP
- `quizzes/routes.py` - Badge awarding
- `dashboard/routes.py` - Dashboard data

### Templates:
- `templates/dashboard/index.html` - Main dashboard
- `templates/leaderboard/index.html` - Leaderboard

### Security:
- `firestore.rules` - Security rules

---

## 🚀 Deployment Commands

```bash
# Deploy security rules
firebase deploy --only firestore:rules

# Start development server
python app.py

# Commit changes
git add .
git commit -m "Transform NoveMath"
git push origin main

# View logs (Railway)
railway logs --tail
```

---

## 🧪 Testing Quick Check

```bash
# 1. Register with OTP
# 2. Complete KC (get 25 XP, "Beginner" rank)
# 3. Complete another KC (50 XP, "Learner" rank)
# 4. Check badge awarded
# 5. Check streak = 1
# 6. Next day, repeat → streak = 2
# 7. Try to edit XP in Firestore → Should fail
```

---

## 🐛 Common Issues

| Issue | Solution |
|-------|----------|
| OTP not showing | Check console logs (dev mode) |
| Rank not updating | Rank is calculated from XP dynamically |
| Streak not incrementing | Only increments once per day |
| Badge duplicates | Check `has_badge()` is called |
| XP edit rejected | Working as intended (security rules) |

---

## 📚 Documentation

- **Full Details:** `IMPLEMENTATION_SUMMARY.md`
- **Deployment:** `DEPLOYMENT_GUIDE.md`
- **Changes:** `CHANGES_SUMMARY.md`
- **This Card:** `QUICK_REFERENCE.md`

---

## 🎓 For Students

### How to Earn XP:
1. Complete lessons (50 XP each)
2. Pass knowledge checks (25 XP each)
3. Score 100% (bonus XP)
4. Complete modules (200 XP)

### How to Rank Up:
- **Beginner → Learner:** Earn 50 XP (2 KCs or 1 lesson)
- **Learner → Achiever:** Earn 100 XP (4 KCs or 2 lessons)
- **Achiever → Math Master:** Earn 150 XP (6 KCs or 3 lessons)

### How to Maintain Streak:
- Complete at least 1 learning activity per day
- Multiple activities same day = still 1 count
- Miss a day = streak resets

### How to Earn Badges:
- Badges awarded automatically on achievements
- Check dashboard to see recent badges
- Visit Badges page to see all available

---

## 👨‍💼 For Admins

### Monitor User Progress:
- Firebase Console → Firestore → users collection
- Check XP, rank, streak, longest_streak

### View Badge Awards:
- Firebase Console → Firestore → badges collection
- Filter by user_id to see specific student

### Check Activities:
- Firestore → learning_activities collection
- Monitor daily engagement

### Adjust Rewards:
- Edit `config.py`
- Update XP_PER_LESSON, XP_PER_KNOWLEDGE_CHECK, etc.
- Redeploy application

---

**Quick Reference Version 1.0 | Updated 2026-08-08**
