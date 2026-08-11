from flask import Blueprint, render_template, session, request
from utils.decorators import login_required
from services.firestore import firestore_service
from utils.helpers import calculate_rank

leaderboard_bp = Blueprint('leaderboard', __name__)

@leaderboard_bp.route('/')
@login_required
def index():
    """View leaderboard with optional time-based filtering"""
    user_id = session.get('user_id')
    filter_type = request.args.get('filter', 'overall')
    
    # Get leaderboard based on filter
    if filter_type == 'week':
        leaderboard = firestore_service.get_leaderboard_by_timeframe('week', limit=10)
    elif filter_type == 'month':
        leaderboard = firestore_service.get_leaderboard_by_timeframe('month', limit=10)
    else:
        leaderboard = firestore_service.get_leaderboard(limit=10)
    
    # Get user's rank
    user_rank = firestore_service.get_user_rank(user_id)
    
    # Get user data
    user_data = firestore_service.get_user(user_id)
    
    # Get total students count
    total_students = firestore_service.count_users()
    
    return render_template('leaderboard/index.html', 
                         leaderboard=leaderboard, 
                         user_rank=user_rank,
                         user=user_data,
                         total_students=total_students,
                         calculate_rank=calculate_rank,
                         current_filter=filter_type)
