from flask import Blueprint, render_template, session
from utils.decorators import login_required
from services.firestore import firestore_service

leaderboard_bp = Blueprint('leaderboard', __name__)

@leaderboard_bp.route('/')
@login_required
def index():
    """View leaderboard"""
    user_id = session.get('user_id')
    
    # Get overall leaderboard
    leaderboard = firestore_service.get_leaderboard(limit=10)
    
    # Get user's rank
    user_rank = firestore_service.get_user_rank(user_id)
    
    # Get user data
    user_data = firestore_service.get_user(user_id)
    
    return render_template('leaderboard/index.html', 
                         leaderboard=leaderboard, 
                         user_rank=user_rank,
                         user=user_data)
