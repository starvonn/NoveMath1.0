from flask import Blueprint, render_template
from utils.decorators import login_required
from services.firestore import firestore_service

announcements_bp = Blueprint('announcements', __name__)

@announcements_bp.route('/')
@login_required
def index():
    """View all announcements"""
    announcements = firestore_service.get_announcements(limit=20)
    return render_template('announcements/index.html', announcements=announcements)
