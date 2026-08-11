from flask import Blueprint, render_template, session
from utils.decorators import login_required
from services.firestore import firestore_service

user_bp = Blueprint('user', __name__)

@user_bp.route('/profile')
@login_required
def profile():
    """View user profile"""
    user_id = session.get('user_id')
    user = firestore_service.get_user(user_id)
    progress = firestore_service.get_user_progress(user_id)
    badges = firestore_service.get_user_badges(user_id)
    
    return render_template('user/profile.html',
                         user=user,
                         progress=progress,
                         badges=badges)

@user_bp.route('/settings')
@login_required
def settings():
    """User settings"""
    user_id = session.get('user_id')
    user = firestore_service.get_user(user_id)
    
    return render_template('user/settings.html', user=user)
