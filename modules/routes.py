from flask import Blueprint, render_template, session
from utils.decorators import login_required
from services.firestore import firestore_service

modules_bp = Blueprint('modules', __name__)

@modules_bp.route('/')
@login_required
def index():
    """List all modules"""
    modules = firestore_service.get_all_modules()
    user_id = session.get('user_id')
    progress = firestore_service.get_user_progress(user_id)
    
    # Get all lessons for progress calculation
    all_lessons = []
    for module in modules:
        lessons = firestore_service.get_lessons_by_module(module['id'])
        all_lessons.extend(lessons)
    
    return render_template('modules/index.html', modules=modules, progress=progress, lessons=all_lessons)

@modules_bp.route('/<module_id>')
@login_required
def view_module(module_id):
    """View specific module"""
    module = firestore_service.get_module(module_id)
    if not module:
        return render_template('errors/404.html'), 404
    
    lessons = firestore_service.get_lessons_by_module(module_id)
    user_id = session.get('user_id')
    progress = firestore_service.get_user_progress(user_id)
    
    # Get pretest and posttest
    pretest = firestore_service.get_pretest(module_id)
    posttest = firestore_service.get_posttest(module_id)
    
    # Check if user took pre-test
    pretest_taken = False
    pretest_attempt = None
    if pretest:
        pretest_attempt = firestore_service.get_pretest_attempt_by_module(user_id, module_id)
        pretest_taken = pretest_attempt is not None
    
    # Check if user took post-test
    posttest_attempt = None
    if posttest:
        posttest_attempt = firestore_service.get_posttest_attempt_by_module(user_id, module_id)
    
    # Check if all lessons completed
    all_lessons_completed = False
    if progress and lessons:
        completed_lessons = progress.get('completed_lessons', [])
        lesson_ids = [lesson['id'] for lesson in lessons]
        all_lessons_completed = all(lid in completed_lessons for lid in lesson_ids)
    
    return render_template('modules/view.html', 
                         module=module, 
                         lessons=lessons, 
                         progress=progress,
                         pretest=pretest,
                         posttest=posttest,
                         pretest_taken=pretest_taken,
                         pretest_attempt=pretest_attempt,
                         posttest_attempt=posttest_attempt,
                         all_lessons_completed=all_lessons_completed)
