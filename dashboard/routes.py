from flask import Blueprint, render_template, session
from utils.decorators import login_required, student_required
from services.firestore import firestore_service
from utils.helpers import calculate_level, calculate_progress_percentage, xp_for_next_level

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/')
@login_required
def index():
    """Student dashboard"""
    user_id = session.get('user_id')
    user_data = firestore_service.get_user(user_id)
    
    if not user_data:
        return render_template('errors/404.html'), 404
    
    # Get user progress
    progress = firestore_service.get_user_progress(user_id)
    
    # Get modules
    modules = firestore_service.get_all_modules()
    
    # Get all lessons for progress calculation
    all_lessons = []
    for module in modules:
        lessons = firestore_service.get_lessons_by_module(module['id'])
        all_lessons.extend(lessons)
    
    # Get recent announcements
    announcements = firestore_service.get_announcements(limit=5)
    
    # Get user badges
    badges = firestore_service.get_user_badges(user_id)
    
    # Get leaderboard preview (top 3)
    leaderboard = firestore_service.get_leaderboard(limit=3)
    
    # Get user rank
    user_rank = firestore_service.get_user_rank(user_id)
    
    # Calculate rank info using new system
    from utils.helpers import calculate_rank, xp_for_next_rank, calculate_progress_percentage, get_rank_info
    
    current_rank = calculate_rank(user_data.get('xp', 0))
    rank_info = get_rank_info(current_rank)
    progress_percentage = calculate_progress_percentage(user_data.get('xp', 0))
    xp_needed = xp_for_next_rank(user_data.get('xp', 0))
    
    # Get daily challenge
    daily_challenge = firestore_service.get_daily_challenge()
    
    context = {
        'user': user_data,
        'progress': progress,
        'modules': modules,
        'lessons': all_lessons,
        'announcements': announcements,
        'badges': badges[:6],  # Show recent 6 badges
        'leaderboard': leaderboard,
        'user_rank': user_rank,
        'current_rank': current_rank,
        'rank_info': rank_info,
        'progress_percentage': progress_percentage,
        'xp_needed': xp_needed,
        'daily_challenge': daily_challenge
    }
    
    return render_template('dashboard/index.html', **context)
