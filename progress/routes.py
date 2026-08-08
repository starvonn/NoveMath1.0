from flask import Blueprint, render_template, session
from utils.decorators import login_required
from services.firestore import firestore_service

progress_bp = Blueprint('progress', __name__)

@progress_bp.route('/')
@login_required
def index():
    """View user progress"""
    user_id = session.get('user_id')
    user_data = firestore_service.get_user(user_id)
    progress = firestore_service.get_user_progress(user_id)
    modules = firestore_service.get_all_modules()
    
    # Calculate progress percentage for each module
    module_progress = {}
    module_lessons_completed = {}
    module_lessons_total = {}
    
    for module in modules:
        # Get total lessons for this module
        lessons = firestore_service.get_lessons_by_module(module['id'])
        total_lessons = len(lessons)
        
        # Count completed lessons from progress
        completed_lessons = 0
        if progress and 'completed_lessons' in progress:
            for lesson_id in progress['completed_lessons']:
                # Check if this lesson belongs to this module
                for lesson in lessons:
                    if lesson['id'] == lesson_id:
                        completed_lessons += 1
                        break
        
        # Store values
        module_lessons_total[module['id']] = total_lessons
        module_lessons_completed[module['id']] = completed_lessons
        
        # Calculate percentage
        if total_lessons > 0:
            percentage = round((completed_lessons / total_lessons) * 100)
        else:
            percentage = 0
            
        module_progress[module['id']] = percentage
    
    # Calculate overall stats
    completed_lessons = len(progress.get('completed_lessons', [])) if progress else 0
    completed_kcs = len(progress.get('completed_kcs', [])) if progress else 0
    
    return render_template('progress/index.html', 
                         user=user_data, 
                         progress=progress,
                         modules=modules,
                         module_progress=module_progress,
                         module_lessons_completed=module_lessons_completed,
                         module_lessons_total=module_lessons_total,
                         completed_lessons=completed_lessons,
                         completed_kcs=completed_kcs)
