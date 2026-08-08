from flask import Blueprint, render_template, session, request
from utils.decorators import login_required
from services.firestore import firestore_service
from google.cloud.firestore import FieldFilter

lessons_bp = Blueprint('lessons', __name__)

@lessons_bp.route('/<lesson_id>')
@login_required
def view_lesson(lesson_id):
    """View lesson content"""
    lesson = firestore_service.get_lesson(lesson_id)
    if not lesson:
        return render_template('errors/404.html'), 404
    
    user_id = session.get('user_id')
    module_id = lesson.get('module_id')
    
    # Check if user took pre-test
    pretest = firestore_service.get_pretest(module_id)
    pretest_taken = False
    if pretest:
        pretest_attempt = firestore_service.get_test_attempt(user_id, pretest['id'], 'pretest')
        pretest_taken = pretest_attempt is not None
    
    # Redirect to module if pre-test not taken
    if not pretest_taken:
        session['pretest_required'] = True
        session['required_module_id'] = module_id
        from flask import redirect, url_for
        return redirect(url_for('modules.view_module', module_id=module_id))
    
    lesson_parts = firestore_service.get_lesson_parts(lesson_id)
    progress = firestore_service.get_user_progress(user_id)
    
    # Check if user wants to see part 2 (via URL parameter)
    show_part_2 = request.args.get('part2', 'false') == 'true'
    
    # Get knowledge check for this lesson
    knowledge_check = None
    try:
        kc_docs = firestore_service.db.collection('knowledge_checks')\
            .where(filter=FieldFilter('lesson_id', '==', lesson_id))\
            .limit(1)\
            .stream()
        for doc in kc_docs:
            knowledge_check = {'id': doc.id, **doc.to_dict()}
            break
    except Exception as e:
        print(f"Error fetching KC: {e}")
    
    # Get next lesson
    next_lesson = None
    try:
        current_order = lesson.get('order', 1)
        
        if module_id:
            next_docs = firestore_service.db.collection('lessons')\
                .where(filter=FieldFilter('module_id', '==', module_id))\
                .where(filter=FieldFilter('order', '==', current_order + 1))\
                .limit(1)\
                .stream()
            for doc in next_docs:
                next_lesson = {'id': doc.id, **doc.to_dict()}
                break
    except Exception as e:
        print(f"Error fetching next lesson: {e}")
    
    # Check if user passed knowledge check
    kc_passed = False
    if knowledge_check:
        try:
            kc_attempt = firestore_service.get_kc_attempt(user_id, knowledge_check['id'])
            if kc_attempt and kc_attempt.get('passed'):
                kc_passed = True
        except Exception as e:
            print(f"Error checking KC status: {e}")
    
    # Check if this is the last lesson and all lessons completed
    is_last_lesson = not next_lesson
    all_lessons_completed = False
    if is_last_lesson and kc_passed:
        # Check if all lessons in module are completed
        all_lessons = firestore_service.get_lessons_by_module(module_id)
        completed_lessons = progress.get('completed_lessons', []) if progress else []
        lesson_ids = [l['id'] for l in all_lessons]
        all_lessons_completed = all(lid in completed_lessons for lid in lesson_ids)
    
    return render_template('lessons/view.html', 
                         lesson=lesson, 
                         lesson_parts=lesson_parts, 
                         progress=progress,
                         knowledge_check=knowledge_check,
                         next_lesson=next_lesson,
                         kc_passed=kc_passed,
                         show_part_2=show_part_2,
                         is_last_lesson=is_last_lesson,
                         all_lessons_completed=all_lessons_completed,
                         module_id=module_id)
