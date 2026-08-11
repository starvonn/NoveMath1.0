from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from utils.decorators import login_required, admin_required
from services.firestore import firestore_service
from utils.helpers import calculate_rank, get_rank_info
from datetime import datetime, timedelta

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/')
@admin_required
def dashboard():
    """Admin dashboard with overview"""
    # Get only students (exclude admin)
    all_users = firestore_service.get_all_students()
    students = [u for u in all_users if u.get('role') != 'admin']
    
    modules = firestore_service.get_all_modules()
    
    # Calculate statistics
    total_students = len(students)
    
    # Count active students (safely handle timezone issues)
    active_students = 0
    for s in students:
        last_login = s.get('last_login')
        if last_login:
            try:
                # Make datetime timezone-naive if needed
                if hasattr(last_login, 'tzinfo') and last_login.tzinfo is not None:
                    last_login = last_login.replace(tzinfo=None)
                days_since_login = (datetime.now() - last_login).days
                if days_since_login <= 7:
                    active_students += 1
            except:
                continue
    
    total_modules = len(modules)
    
    # Get recent activity (last 10 students who logged in)
    def get_login_time(student):
        last_login = student.get('last_login')
        if not last_login:
            return datetime.min
        # Make timezone-naive if needed
        if hasattr(last_login, 'tzinfo') and last_login.tzinfo is not None:
            return last_login.replace(tzinfo=None)
        return last_login
    
    recent_students = sorted(students, key=get_login_time, reverse=True)[:10]
    
    # Calculate average XP
    avg_xp = sum(s.get('xp', 0) for s in students) / total_students if total_students > 0 else 0
    
    # Get user info
    user_id = session.get('user_id')
    user_data = firestore_service.get_user(user_id)
    
    context = {
        'user': user_data,
        'total_students': total_students,
        'active_students': active_students,
        'total_modules': total_modules,
        'avg_xp': round(avg_xp),
        'recent_students': recent_students,
        'modules': modules,
        'calculate_rank': calculate_rank
    }
    
    return render_template('admin/dashboard.html', **context)

@admin_bp.route('/students')
@admin_required
def students():
    """View all students with their progress"""
    print("=" * 50)
    print("STUDENTS ROUTE CALLED")
    print("=" * 50)
    try:
        # Get only students (exclude admin)
        all_users = firestore_service.get_all_students()
        students_list = [u for u in all_users if u.get('role') != 'admin']
        print(f"Found {len(students_list)} students")
        
        # Enrich student data with progress info
        for student in students_list:
            student_id = student['id']
            
            # Get progress
            try:
                progress = firestore_service.get_user_progress(student_id)
                student['completed_lessons'] = len(progress.get('completed_lessons', [])) if progress else 0
            except:
                student['completed_lessons'] = 0
            
            # Get badges
            try:
                badges = firestore_service.get_user_badges(student_id)
                student['total_badges'] = len(badges)
            except:
                student['total_badges'] = 0
            
            # Calculate rank
            rank_name = calculate_rank(student.get('xp', 0))
            rank_details = get_rank_info(rank_name)
            student['rank'] = rank_name
            student['rank_color'] = rank_details.get('color', 'secondary')
        
        # Sort by XP descending
        students_list.sort(key=lambda x: x.get('xp', 0), reverse=True)
        
        # Get user info for header
        user_id = session.get('user_id')
        user_data = firestore_service.get_user(user_id)
        
        print("Rendering admin/students.html template")
        return render_template('admin/students.html', students=students_list, user=user_data)
    except Exception as e:
        print(f"ERROR in students route: {str(e)}")
        import traceback
        traceback.print_exc()
        flash(f'Error loading students: {str(e)}', 'danger')
        return redirect(url_for('admin.dashboard'))

@admin_bp.route('/student/<student_id>')
@admin_required
def student_detail(student_id):
    """View detailed student information"""
    student = firestore_service.get_user(student_id)
    
    if not student:
        flash('Student not found', 'danger')
        return redirect(url_for('admin.students'))
    
    # Get student progress
    progress = firestore_service.get_user_progress(student_id)
    
    # Get all modules
    modules = firestore_service.get_all_modules()
    
    # Get badges
    badges = firestore_service.get_user_badges(student_id)
    
    # Get test attempts for all modules
    module_progress = []
    for module in modules:
        module_id = module['id']
        
        # Get pre-test attempt
        pretest_attempt = firestore_service.get_pretest_attempt_by_module(student_id, module_id)
        
        # Get post-test attempt
        posttest_attempt = firestore_service.get_posttest_attempt_by_module(student_id, module_id)
        
        # Get lessons
        lessons = firestore_service.get_lessons_by_module(module_id)
        completed_lessons = progress.get('completed_lessons', []) if progress else []
        completed_count = len([l for l in lessons if l['id'] in completed_lessons])
        
        module_info = {
            'module': module,
            'pretest_score': pretest_attempt.get('score') if pretest_attempt else None,
            'pretest_date': pretest_attempt.get('completed_at') if pretest_attempt else None,
            'posttest_score': posttest_attempt.get('score') if posttest_attempt else None,
            'posttest_date': posttest_attempt.get('completed_at') if posttest_attempt else None,
            'lessons_completed': completed_count,
            'total_lessons': len(lessons),
            'progress': round((completed_count / len(lessons)) * 100) if lessons else 0
        }
        
        module_progress.append(module_info)
    
    # Calculate rank
    rank_info = calculate_rank(student.get('xp', 0))
    
    # Get user info for header
    user_id = session.get('user_id')
    user_data = firestore_service.get_user(user_id)
    
    context = {
        'user': user_data,
        'student': student,
        'student_id': student_id,
        'rank_info': rank_info,
        'badges': badges,
        'module_progress': module_progress,
        'progress': progress
    }
    
    return render_template('admin/student_detail.html', **context)

@admin_bp.route('/modules')
@admin_required
def modules():
    """View all modules"""
    modules = firestore_service.get_all_modules()
    
    # Get only students (exclude admin)
    all_users = firestore_service.get_all_students()
    students = [u for u in all_users if u.get('role') != 'admin']
    
    # Get statistics for each module
    for module in modules:
        module_id = module['id']
        
        # Get lessons count
        lessons = firestore_service.get_lessons_by_module(module_id)
        module['lesson_count'] = len(lessons)  # Fix: use lesson_count not lessons_count
        
        started_count = 0
        completed_count = 0
        
        for student in students:
            progress = firestore_service.get_user_progress(student['id'])
            if progress:
                completed_lessons = progress.get('completed_lessons', [])
                lesson_ids = [l['id'] for l in lessons]
                
                # Check if any lesson is completed
                if any(l_id in completed_lessons for l_id in lesson_ids):
                    started_count += 1
                    
                # Check if all lessons are completed
                if all(l_id in completed_lessons for l_id in lesson_ids):
                    completed_count += 1
        
        module['students_started'] = started_count
        module['students_completed'] = completed_count
    
    # Get user info for header
    user_id = session.get('user_id')
    user_data = firestore_service.get_user(user_id)
    
    return render_template('admin/modules.html', modules=modules, user=user_data)

@admin_bp.route('/announcements')
@admin_required
def announcements():
    """Manage announcements"""
    announcements = firestore_service.get_announcements(limit=20)
    
    # Get user info for header
    user_id = session.get('user_id')
    user_data = firestore_service.get_user(user_id)
    
    return render_template('admin/announcements.html', announcements=announcements, user=user_data)

@admin_bp.route('/create-announcement', methods=['POST'])
@admin_required
def create_announcement():
    """Create new announcement"""
    title = request.form.get('title')
    message = request.form.get('message')
    announcement_type = request.form.get('type', 'info')
    
    # Get admin user info
    user_id = session.get('user_id')
    user_data = firestore_service.get_user(user_id)
    
    if title and message:
        firestore_service.create_announcement({
            'title': title,
            'message': message,
            'type': announcement_type,
            'created_by': user_data.get('username', 'Admin')
        })
        flash('Announcement created successfully', 'success')
    else:
        flash('Please provide title and message', 'danger')
    
    return redirect(url_for('admin.announcements'))

@admin_bp.route('/test-scores')
@admin_required
def test_scores():
    """View all students' test scores compiled"""
    print("=" * 50)
    print("TEST SCORES ROUTE CALLED")
    print("=" * 50)
    try:
        # Get all students
        all_users = firestore_service.get_all_students()
        students_list = [u for u in all_users if u.get('role') != 'admin']
        print(f"Found {len(students_list)} students")
        
        # Get all modules
        modules = firestore_service.get_all_modules()
        print(f"Found {len(modules)} modules")
        
        # Compile test scores for all students
        student_scores = []
        for student in students_list:
            student_id = student['id']
            
            # Get rank based on XP
            rank_name = calculate_rank(student.get('xp', 0))
            
            scores_by_module = []
            for module in modules:
                module_id = module['id']
                
                # Get pre-test and post-test scores
                try:
                    pretest_attempt = firestore_service.get_pretest_attempt_by_module(student_id, module_id)
                    posttest_attempt = firestore_service.get_posttest_attempt_by_module(student_id, module_id)
                    
                    # Debug output
                    if pretest_attempt:
                        print(f"  Student {student_id}, Module {module_id}: Pre-test score={pretest_attempt.get('score')}, correct={pretest_attempt.get('correct')}, total={pretest_attempt.get('total')}")
                    if posttest_attempt:
                        print(f"  Student {student_id}, Module {module_id}: Post-test score={posttest_attempt.get('score')}, correct={posttest_attempt.get('correct')}, total={posttest_attempt.get('total')}")
                    
                    # Get actual scores from database
                    pretest_actual = None
                    pretest_score = None
                    posttest_actual = None
                    posttest_score = None
                    
                    if pretest_attempt:
                        correct = pretest_attempt.get('correct', 0)
                        total = pretest_attempt.get('total', 30)  # Default to 30 if not specified
                        pretest_actual = f"{correct}/{total}"
                        pretest_score = pretest_attempt.get('score')
                    
                    if posttest_attempt:
                        correct = posttest_attempt.get('correct', 0)
                        total = posttest_attempt.get('total', 30)  # Default to 30 if not specified
                        posttest_actual = f"{correct}/{total}"
                        posttest_score = posttest_attempt.get('score')
                    
                    scores_by_module.append({
                        'module_title': module['title'],
                        'pretest_score': pretest_score,
                        'pretest_actual': pretest_actual,
                        'posttest_score': posttest_score,
                        'posttest_actual': posttest_actual,
                        'improvement': (posttest_score - pretest_score) if (pretest_score is not None and posttest_score is not None) else None
                    })
                except Exception as e:
                    print(f"Error getting scores for student {student_id}, module {module_id}: {str(e)}")
                    scores_by_module.append({
                        'module_title': module['title'],
                        'pretest_score': None,
                        'pretest_actual': None,
                        'posttest_score': None,
                        'posttest_actual': None,
                        'improvement': None
                    })
            
            student_scores.append({
                'student': student,
                'rank': rank_name,
                'modules': scores_by_module
            })
        
        # Sort by XP (highest first)
        student_scores.sort(key=lambda x: x['student'].get('xp', 0), reverse=True)
        
        # Get user info for header
        user_id = session.get('user_id')
        user_data = firestore_service.get_user(user_id)
        
        print("Rendering admin/test_scores.html template")
        return render_template('admin/test_scores.html', 
                             student_scores=student_scores, 
                             modules=modules,
                             user=user_data)
    except Exception as e:
        print(f"ERROR in test_scores route: {str(e)}")
        import traceback
        traceback.print_exc()
        flash(f'Error loading test scores: {str(e)}', 'danger')
        return redirect(url_for('admin.dashboard'))
