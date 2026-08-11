import firebase_admin
from firebase_admin import credentials, firestore
from google.cloud.firestore import FieldFilter
from datetime import datetime
import os

class FirestoreService:
    """Service for interacting with Google Firestore"""
    
    _instance = None
    _db = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(FirestoreService, cls).__new__(cls)
            cls._instance._initialize()
        return cls._instance
    
    def _initialize(self):
        """Initialize Firebase Admin SDK"""
        try:
            # Check if Firebase app is already initialized
            firebase_admin.get_app()
        except ValueError:
            # Prefer JSON env var (Railway/cloud), fall back to file path (local)
            cred_json = os.getenv('FIREBASE_CREDENTIALS_JSON')
            if cred_json:
                import json
                cred_dict = json.loads(cred_json)
                cred = credentials.Certificate(cred_dict)
                firebase_admin.initialize_app(cred)
            else:
                cred_path = os.getenv('FIREBASE_CREDENTIALS_PATH', 'firebase-credentials.json')
                if os.path.exists(cred_path):
                    cred = credentials.Certificate(cred_path)
                    firebase_admin.initialize_app(cred)
                else:
                    raise FileNotFoundError(
                        "Firebase credentials not found. Set FIREBASE_CREDENTIALS_JSON env var "
                        f"or place the credentials file at '{cred_path}'."
                    )

        # Build Firestore client with scoped credentials so it uses REST (HTTPS)
        # instead of gRPC — avoids indefinite hangs on Railway and restricted networks
        import google.auth.transport.requests
        from google.cloud.firestore_v1.client import Client as FSClient
        fa_app = firebase_admin.get_app()
        fa_cred = fa_app.credential.get_credential()
        scoped_cred = fa_cred.with_scopes([
            'https://www.googleapis.com/auth/datastore',
            'https://www.googleapis.com/auth/cloud-platform',
        ])
        auth_req = google.auth.transport.requests.Request()
        scoped_cred.refresh(auth_req)
        self._db = FSClient(project=fa_app.project_id, credentials=scoped_cred)
    
    @property
    def db(self):
        """Get Firestore database client"""
        return self._db
    
    # User operations
    def create_user(self, user_id, user_data):
        """Create a new user document"""
        user_data['created_at'] = datetime.now()
        user_data['updated_at'] = datetime.now()
        self._db.collection('users').document(user_id).set(user_data)
        return user_id
    
    def get_user(self, user_id):
        """Get user by ID"""
        doc = self._db.collection('users').document(user_id).get()
        return doc.to_dict() if doc.exists else None
    
    def get_user_by_email(self, email):
        """Get user by email"""
        docs = self._db.collection('users')\
            .where(filter=FieldFilter('email', '==', email))\
            .limit(1)\
            .stream()
        for doc in docs:
            return {'id': doc.id, **doc.to_dict()}
        return None
    
    def update_user(self, user_id, update_data):
        """Update user document"""
        update_data['updated_at'] = datetime.now()
        self._db.collection('users').document(user_id).update(update_data)
    
    def get_all_students(self):
        """Get all students"""
        docs = self._db.collection('users').where(filter=FieldFilter('role', '==', 'student')).stream()
        return [{'id': doc.id, **doc.to_dict()} for doc in docs]
    
    # Module operations
    def create_module(self, module_data):
        """Create a new module"""
        module_data['created_at'] = datetime.now()
        module_data['updated_at'] = datetime.now()
        doc_ref = self._db.collection('modules').document()
        doc_ref.set(module_data)
        return doc_ref.id
    
    def get_module(self, module_id):
        """Get module by ID"""
        doc = self._db.collection('modules').document(module_id).get()
        return {'id': doc.id, **doc.to_dict()} if doc.exists else None
    
    def get_all_modules(self):
        """Get all modules"""
        docs = self._db.collection('modules').order_by('order').stream()
        return [{'id': doc.id, **doc.to_dict()} for doc in docs]
    
    def update_module(self, module_id, update_data):
        """Update module document"""
        update_data['updated_at'] = datetime.now()
        self._db.collection('modules').document(module_id).update(update_data)
    
    def delete_module(self, module_id):
        """Delete module"""
        self._db.collection('modules').document(module_id).delete()
    
    # Lesson operations
    def create_lesson(self, lesson_data):
        """Create a new lesson"""
        lesson_data['created_at'] = datetime.now()
        lesson_data['updated_at'] = datetime.now()
        doc_ref = self._db.collection('lessons').document()
        doc_ref.set(lesson_data)
        return doc_ref.id
    
    def get_lesson(self, lesson_id):
        """Get lesson by ID"""
        doc = self._db.collection('lessons').document(lesson_id).get()
        return {'id': doc.id, **doc.to_dict()} if doc.exists else None
    
    def get_lessons_by_module(self, module_id):
        """Get all lessons for a module"""
        docs = self._db.collection('lessons').where(filter=FieldFilter('module_id', '==', module_id)).order_by('order').stream()
        return [{'id': doc.id, **doc.to_dict()} for doc in docs]
    
    def update_lesson(self, lesson_id, update_data):
        """Update lesson document"""
        update_data['updated_at'] = datetime.now()
        self._db.collection('lessons').document(lesson_id).update(update_data)
    
    # Lesson Part operations
    def create_lesson_part(self, lesson_part_data):
        """Create a new lesson part"""
        lesson_part_data['created_at'] = datetime.now()
        doc_ref = self._db.collection('lesson_parts').document()
        doc_ref.set(lesson_part_data)
        return doc_ref.id
    
    def get_lesson_parts(self, lesson_id):
        """Get all parts for a lesson"""
        docs = self._db.collection('lesson_parts').where(filter=FieldFilter('lesson_id', '==', lesson_id)).order_by('order').stream()
        return [{'id': doc.id, **doc.to_dict()} for doc in docs]
    
    # Progress operations
    def get_user_progress(self, user_id):
        """Get user progress"""
        doc = self._db.collection('progress').document(user_id).get()
        return doc.to_dict() if doc.exists else None
    
    def update_user_progress(self, user_id, progress_data):
        """Update user progress"""
        progress_data['updated_at'] = datetime.now()
        self._db.collection('progress').document(user_id).set(progress_data, merge=True)
    
    def mark_lesson_complete(self, user_id, lesson_id):
        """Mark a lesson as completed and award XP"""
        progress_ref = self._db.collection('progress').document(user_id)
        
        # Get current progress
        progress_doc = progress_ref.get()
        if progress_doc.exists:
            progress_data = progress_doc.to_dict()
            completed_lessons = progress_data.get('completed_lessons', [])
            if lesson_id not in completed_lessons:
                completed_lessons.append(lesson_id)
                progress_ref.update({
                    'completed_lessons': completed_lessons,
                    'updated_at': datetime.now()
                })
                # Award 50 XP for lesson completion
                self.award_xp(user_id, 50)
        else:
            # Create new progress document
            progress_ref.set({
                'user_id': user_id,
                'completed_lessons': [lesson_id],
                'created_at': datetime.now(),
                'updated_at': datetime.now()
            })
            # Award 50 XP for lesson completion
            self.award_xp(user_id, 50)
    
    # Quiz operations
    def create_knowledge_check(self, kc_data):
        """Create knowledge check"""
        kc_data['created_at'] = datetime.now()
        doc_ref = self._db.collection('knowledge_checks').document()
        doc_ref.set(kc_data)
        return doc_ref.id
    
    def get_knowledge_check(self, kc_id):
        """Get knowledge check by ID"""
        doc = self._db.collection('knowledge_checks').document(kc_id).get()
        return {'id': doc.id, **doc.to_dict()} if doc.exists else None
    
    def save_knowledge_check_answer(self, answer_data):
        """Save knowledge check answer"""
        answer_data['answered_at'] = datetime.now()
        doc_ref = self._db.collection('knowledge_check_answers').document()
        doc_ref.set(answer_data)
        return doc_ref.id
    
    def get_knowledge_check_answers(self, user_id, kc_id):
        """Get user's answers for a knowledge check"""
        docs = self._db.collection('knowledge_check_answers')\
            .where(filter=FieldFilter('user_id', '==', user_id))\
            .where(filter=FieldFilter('knowledge_check_id', '==', kc_id))\
            .stream()
        return [{'id': doc.id, **doc.to_dict()} for doc in docs]
    
    def save_kc_answer(self, user_id, kc_id, answer_data):
        """Save individual KC answer"""
        data = {
            'user_id': user_id,
            'kc_id': kc_id,
            'question_id': answer_data.get('question_id'),
            'answer': answer_data.get('answer'),
            'answered_at': datetime.now()
        }
        doc_ref = self._db.collection('knowledge_check_answers').document()
        doc_ref.set(data)
        return doc_ref.id
    
    def save_kc_attempt(self, attempt_data):
        """Save KC attempt with score"""
        doc_ref = self._db.collection('kc_attempts').document()
        doc_ref.set(attempt_data)
        return doc_ref.id
    
    def get_kc_attempt(self, user_id, kc_id):
        """Get user's KC attempt"""
        docs = self._db.collection('kc_attempts')\
            .where(filter=FieldFilter('user_id', '==', user_id))\
            .where(filter=FieldFilter('kc_id', '==', kc_id))\
            .order_by('completed_at', direction=firestore.Query.DESCENDING)\
            .limit(1)\
            .stream()
        for doc in docs:
            return {'id': doc.id, **doc.to_dict()}
        return None
    
    def award_xp(self, user_id, xp_amount):
        """Award XP to user"""
        user_ref = self._db.collection('users').document(user_id)
        user_ref.update({
            'xp': firestore.Increment(xp_amount),
            'updated_at': datetime.now()
        })
    
    # Pre-test operations
    def create_pretest(self, test_data):
        """Create pre-test"""
        test_data['created_at'] = datetime.now()
        doc_ref = self._db.collection('pretests').document()
        doc_ref.set(test_data)
        return doc_ref.id
    
    def get_pretest(self, module_id):
        """Get pre-test for a module"""
        docs = self._db.collection('pretests').where(filter=FieldFilter('module_id', '==', module_id)).limit(1).stream()
        for doc in docs:
            return {'id': doc.id, **doc.to_dict()}
        return None
    
    def get_pretest_by_id(self, test_id):
        """Get pre-test by ID"""
        doc = self._db.collection('pretests').document(test_id).get()
        return {'id': doc.id, **doc.to_dict()} if doc.exists else None
    
    def save_pretest_answer(self, user_id, test_id, answer_data):
        """Save pre-test answer"""
        data = {
            'user_id': user_id,
            'test_id': test_id,
            'question_id': answer_data.get('question_id'),
            'answer': answer_data.get('answer'),
            'answered_at': datetime.now()
        }
        doc_ref = self._db.collection('pretest_answers').document()
        doc_ref.set(data)
        return doc_ref.id
    
    def save_test_attempt(self, attempt_data):
        """Save test attempt (pretest or posttest)"""
        collection = 'pretest_attempts' if attempt_data['test_type'] == 'pretest' else 'posttest_attempts'
        doc_ref = self._db.collection(collection).document()
        doc_ref.set(attempt_data)
        return doc_ref.id
    
    def get_test_attempt(self, user_id, test_id, test_type):
        """Get user's most recent test attempt"""
        collection = 'pretest_attempts' if test_type == 'pretest' else 'posttest_attempts'
        docs = self._db.collection(collection)\
            .where(filter=FieldFilter('user_id', '==', user_id))\
            .where(filter=FieldFilter('test_id', '==', test_id))\
            .limit(1)\
            .stream()
        for doc in docs:
            return {'id': doc.id, **doc.to_dict()}
        return None

    def get_pretest_attempt_by_module(self, user_id, module_id):
        """Get user's most recent pre-test attempt for a module"""
        docs = self._db.collection('pretest_attempts')\
            .where(filter=FieldFilter('user_id', '==', user_id))\
            .where(filter=FieldFilter('module_id', '==', module_id))\
            .limit(1)\
            .stream()
        for doc in docs:
            return {'id': doc.id, **doc.to_dict()}
        return None

    def get_posttest_attempt_by_module(self, user_id, module_id):
        """Get user's most recent post-test attempt for a module"""
        docs = self._db.collection('posttest_attempts')\
            .where(filter=FieldFilter('user_id', '==', user_id))\
            .where(filter=FieldFilter('module_id', '==', module_id))\
            .limit(1)\
            .stream()
        for doc in docs:
            return {'id': doc.id, **doc.to_dict()}
        return None
    
    # Post-test operations
    def create_posttest(self, test_data):
        """Create post-test"""
        test_data['created_at'] = datetime.now()
        doc_ref = self._db.collection('posttests').document()
        doc_ref.set(test_data)
        return doc_ref.id
    
    def get_posttest(self, module_id):
        """Get post-test for a module"""
        docs = self._db.collection('posttests').where(filter=FieldFilter('module_id', '==', module_id)).limit(1).stream()
        for doc in docs:
            return {'id': doc.id, **doc.to_dict()}
        return None
    
    def get_posttest_by_id(self, test_id):
        """Get post-test by ID"""
        doc = self._db.collection('posttests').document(test_id).get()
        return {'id': doc.id, **doc.to_dict()} if doc.exists else None
    
    def save_posttest_answer(self, user_id, test_id, answer_data):
        """Save post-test answer"""
        data = {
            'user_id': user_id,
            'test_id': test_id,
            'question_id': answer_data.get('question_id'),
            'answer': answer_data.get('answer'),
            'answered_at': datetime.now()
        }
        doc_ref = self._db.collection('posttest_answers').document()
        doc_ref.set(data)
        return doc_ref.id
    
    # Leaderboard operations
    def get_leaderboard(self, leaderboard_type='overall', limit=10):
        """Get leaderboard (excludes admin users)"""
        docs = self._db.collection('users')\
            .where(filter=FieldFilter('role', '==', 'student'))\
            .order_by('xp', direction=firestore.Query.DESCENDING)\
            .limit(limit)\
            .stream()
        return [{'id': doc.id, **doc.to_dict()} for doc in docs]
    
    def get_leaderboard_by_timeframe(self, timeframe='week', limit=10):
        """Get leaderboard filtered by timeframe (week/month)"""
        from datetime import datetime, timedelta
        
        # Calculate cutoff date
        if timeframe == 'week':
            cutoff_date = datetime.now() - timedelta(days=7)
        elif timeframe == 'month':
            cutoff_date = datetime.now() - timedelta(days=30)
        else:
            cutoff_date = datetime.now() - timedelta(days=365)  # year
        
        # Get all students with their activity
        # Since we don't track weekly/monthly XP separately,
        # we'll show students who were active in the timeframe, sorted by total XP
        try:
            # Try to filter by updated_at field
            docs = self._db.collection('users')\
                .where(filter=FieldFilter('role', '==', 'student'))\
                .where(filter=FieldFilter('updated_at', '>=', cutoff_date))\
                .order_by('updated_at', direction=firestore.Query.DESCENDING)\
                .stream()
            
            # Get all matching users and sort by XP
            users = [{'id': doc.id, **doc.to_dict()} for doc in docs]
            users.sort(key=lambda x: x.get('xp', 0), reverse=True)
            return users[:limit]
        except:
            # If the query fails (e.g., missing index), fall back to overall leaderboard
            return self.get_leaderboard(limit=limit)
    
    def get_user_rank(self, user_id):
        """Get user's rank on leaderboard (excludes admin from counting)"""
        user = self.get_user(user_id)
        if not user:
            return None
        
        users_above = self._db.collection('users')\
            .where(filter=FieldFilter('role', '==', 'student'))\
            .where(filter=FieldFilter('xp', '>', user.get('xp', 0)))\
            .stream()
        
        rank = len(list(users_above)) + 1
        return rank
    
    def count_users(self):
        """Count total number of students (excludes admin)"""
        docs = self._db.collection('users')\
            .where(filter=FieldFilter('role', '==', 'student'))\
            .stream()
        return len(list(docs))
    
    # Badge operations
    def award_badge(self, user_id, badge_data):
        """Award badge to user"""
        badge_data['awarded_at'] = datetime.now()
        badge_data['user_id'] = user_id
        doc_ref = self._db.collection('badges').document()
        doc_ref.set(badge_data)
        return doc_ref.id
    
    def get_user_badges(self, user_id):
        """Get user's badges"""
        docs = self._db.collection('badges').where(filter=FieldFilter('user_id', '==', user_id)).stream()
        badges = []
        for doc in docs:
            badge_data = doc.to_dict()
            # Map database fields to template fields
            badges.append({
                'id': doc.id,
                'badge_id': badge_data.get('badge_type', ''),
                'name': badge_data.get('badge_name', ''),
                'description': badge_data.get('badge_description', ''),
                'awarded_at': badge_data.get('awarded_at'),
                'user_id': badge_data.get('user_id')
            })
        return badges
    
    def has_badge(self, user_id, badge_type):
        """Check if user already has a specific badge"""
        docs = self._db.collection('badges')\
            .where(filter=FieldFilter('user_id', '==', user_id))\
            .where(filter=FieldFilter('badge_type', '==', badge_type))\
            .limit(1)\
            .stream()
        return len(list(docs)) > 0
    
    def check_and_award_badge(self, user_id, badge_type, badge_name, badge_description):
        """Award badge to user if they don't already have it"""
        if not self.has_badge(user_id, badge_type):
            badge_data = {
                'badge_type': badge_type,
                'badge_name': badge_name,
                'badge_description': badge_description
            }
            return self.award_badge(user_id, badge_data)
        return None
    
    # Streak operations
    def update_streak(self, user_id):
        """Update user's learning streak"""
        user = self.get_user(user_id)
        if not user:
            return None
        
        today = datetime.now().date()
        last_activity = user.get('last_activity_date')
        
        # Convert last_activity to date if it's a datetime or string
        if last_activity:
            if isinstance(last_activity, str):
                last_activity = datetime.fromisoformat(last_activity).date()
            elif isinstance(last_activity, datetime):
                last_activity = last_activity.date()
        
        current_streak = user.get('streak', 0)
        
        # If no last activity or last activity was today, don't update
        if not last_activity:
            # First activity ever
            self.update_user(user_id, {
                'streak': 1,
                'last_activity_date': today.isoformat(),
                'longest_streak': max(1, user.get('longest_streak', 0))
            })
            return 1
        
        # If already logged activity today, return current streak
        if last_activity == today:
            return current_streak
        
        # Calculate days since last activity
        days_diff = (today - last_activity).days
        
        if days_diff == 1:
            # Consecutive day - increment streak
            new_streak = current_streak + 1
            self.update_user(user_id, {
                'streak': new_streak,
                'last_activity_date': today.isoformat(),
                'longest_streak': max(new_streak, user.get('longest_streak', 0))
            })
            return new_streak
        else:
            # Streak broken - reset to 1
            self.update_user(user_id, {
                'streak': 1,
                'last_activity_date': today.isoformat()
            })
            return 1
    
    def record_learning_activity(self, user_id, activity_type):
        """Record a learning activity and update streak"""
        # Update streak only once per day
        new_streak = self.update_streak(user_id)
        
        # Record the activity
        activity_data = {
            'user_id': user_id,
            'activity_type': activity_type,
            'timestamp': datetime.now()
        }
        doc_ref = self._db.collection('learning_activities').document()
        doc_ref.set(activity_data)
        
        return new_streak
    
    # Announcement operations
    def create_announcement(self, announcement_data):
        """Create announcement"""
        announcement_data['created_at'] = datetime.now()
        doc_ref = self._db.collection('announcements').document()
        doc_ref.set(announcement_data)
        return doc_ref.id
    
    def get_announcements(self, limit=10):
        """Get recent announcements"""
        docs = self._db.collection('announcements')\
            .order_by('created_at', direction=firestore.Query.DESCENDING)\
            .limit(limit)\
            .stream()
        return [{'id': doc.id, **doc.to_dict()} for doc in docs]
    
    # Daily Challenge operations
    def create_daily_challenge(self, challenge_data):
        """Create daily challenge"""
        challenge_data['created_at'] = datetime.now()
        challenge_data['date'] = datetime.now().date().isoformat()
        doc_ref = self._db.collection('daily_challenges').document()
        doc_ref.set(challenge_data)
        return doc_ref.id
    
    def get_daily_challenge(self, date=None):
        """Get daily challenge for a date"""
        if date is None:
            date = datetime.now().date().isoformat()
        
        docs = self._db.collection('daily_challenges').where(filter=FieldFilter('date', '==', date)).limit(1).stream()
        for doc in docs:
            return {'id': doc.id, **doc.to_dict()}
        return None

# Create singleton instance
firestore_service = FirestoreService()
