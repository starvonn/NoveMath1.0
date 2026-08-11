from firebase_admin import auth as firebase_auth
from werkzeug.security import generate_password_hash, check_password_hash
from services.firestore import firestore_service
from datetime import datetime
import secrets

class AuthService:
    """Service for authentication and authorization"""
    
    @staticmethod
    def create_user(email, password, username, role='student'):
        """Create a new user with Firebase Auth and Firestore"""
        try:
            # Create Firebase Auth user
            user = firebase_auth.create_user(
                email=email,
                password=password,
                display_name=username
            )
            
            # Create user document in Firestore
            # Store a hashed password so verify_user can check it locally
            user_data = {
                'email': email,
                'username': username,
                'role': role,
                'password': generate_password_hash(password),
                'xp': 0,
                'rank': 'Beginner',
                'level': 1,
                'streak': 0,
                'longest_streak': 0,
                'last_activity_date': None,
                'last_login': datetime.now(),
                'profile_image': None,
                'avatar_frame': 'default',
                'created_at': datetime.now()
            }
            
            firestore_service.create_user(user.uid, user_data)
            
            # Initialize progress document
            progress_data = {
                'user_id': user.uid,
                'modules_completed': [],
                'lessons_completed': [],
                'lesson_parts_completed': [],
                'total_study_time': 0,
                'average_score': 0,
                'created_at': datetime.now()
            }
            firestore_service.update_user_progress(user.uid, progress_data)
            
            return {'success': True, 'user_id': user.uid}
            
        except firebase_auth.EmailAlreadyExistsError:
            return {'success': False, 'error': 'Email already exists'}
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    @staticmethod
    def verify_user(email, password):
        """Verify user credentials against the hashed password stored in Firestore"""
        try:
            firestore_user = firestore_service.get_user_by_email(email)

            if not firestore_user:
                return {'success': False, 'error': 'Invalid email or password'}

            stored_password = firestore_user.get('password')
            if not stored_password:
                return {'success': False, 'error': 'Account has no password set. Please contact support.'}

            if not check_password_hash(stored_password, password):
                return {'success': False, 'error': 'Invalid email or password'}

            # Password correct — update last login
            firestore_service.update_user(firestore_user['id'], {
                'last_login': datetime.now()
            })

            return {
                'success': True,
                'user_id': firestore_user['id'],
                'user_data': firestore_user
            }

        except Exception as e:
            return {'success': False, 'error': 'Invalid email or password'}
    
    @staticmethod
    def get_user_by_id(user_id):
        """Get user by ID"""
        try:
            user_data = firestore_service.get_user(user_id)
            if user_data:
                return {'success': True, 'user_data': user_data}
            return {'success': False, 'error': 'User not found'}
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    @staticmethod
    def update_user_profile(user_id, update_data):
        """Update user profile"""
        try:
            firestore_service.update_user(user_id, update_data)
            return {'success': True}
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    @staticmethod
    def change_password(user_id, new_password):
        """Change user password"""
        try:
            firebase_auth.update_user(user_id, password=new_password)
            return {'success': True}
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    @staticmethod
    def delete_user(user_id):
        """Delete user account"""
        try:
            # Delete from Firebase Auth
            firebase_auth.delete_user(user_id)
            
            # Note: Firestore data can be kept for record or deleted via Cloud Function
            return {'success': True}
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    @staticmethod
    def generate_session_token():
        """Generate a secure session token"""
        return secrets.token_urlsafe(32)
    
    @staticmethod
    def is_admin(user_id):
        """Check if user is admin"""
        user_data = firestore_service.get_user(user_id)
        return user_data and user_data.get('role') == 'admin'
    
    @staticmethod
    def is_student(user_id):
        """Check if user is student"""
        user_data = firestore_service.get_user(user_id)
        return user_data and user_data.get('role') == 'student'

auth_service = AuthService()
