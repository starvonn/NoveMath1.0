from services.firestore import firestore_service
from datetime import datetime, timedelta

class AnalyticsService:
    """Service for analytics and statistics"""
    
    @staticmethod
    def get_student_analytics(user_id):
        """Get comprehensive student analytics"""
        user_data = firestore_service.get_user(user_id)
        progress = firestore_service.get_user_progress(user_id)
        badges = firestore_service.get_user_badges(user_id)
        
        if not user_data or not progress:
            return None
        
        # Calculate strongest and weakest topics
        # This would require analyzing scores per module/topic
        
        return {
            'total_xp': user_data.get('xp', 0),
            'level': user_data.get('level', 1),
            'streak': user_data.get('streak', 0),
            'modules_completed': len(progress.get('modules_completed', [])),
            'lessons_completed': len(progress.get('lessons_completed', [])),
            'total_study_time': progress.get('total_study_time', 0),
            'average_score': progress.get('average_score', 0),
            'badges_earned': len(badges),
            'rank': firestore_service.get_user_rank(user_id)
        }
    
    @staticmethod
    def get_admin_analytics():
        """Get admin dashboard analytics"""
        students = firestore_service.get_all_students()
        modules = firestore_service.get_all_modules()
        
        # Calculate active students (logged in last 7 days)
        week_ago = datetime.now() - timedelta(days=7)
        active_students = sum(
            1 for s in students 
            if s.get('last_login') and 
            (isinstance(s['last_login'], datetime) and s['last_login'] > week_ago or
             isinstance(s['last_login'], str) and datetime.fromisoformat(s['last_login']) > week_ago)
        )
        
        # Calculate average score
        total_score = sum(
            firestore_service.get_user_progress(s['id']).get('average_score', 0) 
            for s in students
        )
        avg_score = total_score / len(students) if students else 0
        
        return {
            'total_students': len(students),
            'active_students': active_students,
            'total_modules': len(modules),
            'average_score': round(avg_score, 1)
        }
    
    @staticmethod
    def get_module_completion_rate(module_id):
        """Get module completion rate"""
        students = firestore_service.get_all_students()
        if not students:
            return 0
        
        completed_count = sum(
            1 for s in students
            if module_id in firestore_service.get_user_progress(s['id']).get('modules_completed', [])
        )
        
        return (completed_count / len(students)) * 100

analytics_service = AnalyticsService()
