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
            user_data = {
                'email': email,
                'username': username,
                'role': role,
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
        """Verify user credentials"""
        try:
            # First, try to get user from Firestore (for admin and legacy accounts)
            firestore_user = firestore_service.get_user_by_email(email)
            
            if firestore_user:
                # Check if user has password hash (Firestore-only account)
                stored_password = firestore_user.get('password')
                if stored_password:
                    # Verify password hash
                    if check_password_hash(stored_password, password):
                        # Update last login
                        firestore_service.update_user(firestore_user['id'], {
                            'last_login': datetime.now()
                        })
                        
                        return {
                            'success': True,
                            'user_id': firestore_user['id'],
                            'user_data': firestore_user
                        }
                    else:
                        return {'success': False, 'error': 'Invalid email or password'}
            
            # Fallback to Firebase Auth (for regular users)
            try:
                user = firebase_auth.get_user_by_email(email)
                
                # Get user data from Firestore
                user_data = firestore_service.get_user(user.uid)
                
                if user_data:
                    # Update last login
                    firestore_service.update_user(user.uid, {
                        'last_login': datetime.now()
                    })
                    
                    return {
                        'success': True,
                        'user_id': user.uid,
                        'user_data': user_data
                    }
                else:
                    return {'success': False, 'error': 'User data not found'}
            except firebase_auth.UserNotFoundError:
                return {'success': False, 'error': 'Invalid email or password'}
                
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
