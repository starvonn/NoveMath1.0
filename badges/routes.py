from flask import Blueprint, render_template, session
from utils.decorators import login_required
from services.firestore import firestore_service

badges_bp = Blueprint('badges', __name__)

@badges_bp.route('/')
@login_required
def index():
    """View user badges"""
    user_id = session.get('user_id')
    user_data = firestore_service.get_user(user_id)
    badges = firestore_service.get_user_badges(user_id)
    
    return render_template('badges/index.html', user=user_data, badges=badges)
