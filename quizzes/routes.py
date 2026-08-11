from flask import Blueprint, render_template, request, session, jsonify
from utils.decorators import login_required
from services.firestore import firestore_service
from datetime import datetime

quizzes_bp = Blueprint('quizzes', __name__)

@quizzes_bp.route('/knowledge-check/<kc_id>')
@login_required
def knowledge_check(kc_id):
    """Take knowledge check"""
    kc = firestore_service.get_knowledge_check(kc_id)
    if not kc:
        return render_template('errors/404.html'), 404
    
    # Check if user already passed this KC
    user_id = session.get('user_id')
    previous_attempt = firestore_service.get_kc_attempt(user_id, kc_id)
    if previous_attempt and previous_attempt.get('passed'):
        # Already passed, redirect to lesson
        return render_template('quizzes/knowledge_check.html', kc=kc, previous_attempt=previous_attempt)
    
    return render_template('quizzes/knowledge_check.html', kc=kc)

@quizzes_bp.route('/api/knowledge-check/<kc_id>/save-answer', methods=['POST'])
@login_required
def save_kc_answer(kc_id):
    """Save knowledge check answer"""
    user_id = session.get('user_id')
    data = request.json
    
    try:
        firestore_service.save_kc_answer(user_id, kc_id, data)
        return jsonify({'success': True, 'message': 'Answer saved'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@quizzes_bp.route('/api/knowledge-check/<kc_id>/submit', methods=['POST'])
@login_required
def submit_kc(kc_id):
    """Submit knowledge check and calculate score"""
    user_id = session.get('user_id')
    data = request.json
    
    try:
        # Get KC questions
        kc = firestore_service.get_knowledge_check(kc_id)
        if not kc:
            return jsonify({'success': False, 'message': 'KC not found'}), 404
        
        # Calculate score
        answers = data.get('answers', [])
        correct = 0
        total = len(kc['questions'])
        
        for i, question in enumerate(kc['questions']):
            if i < len(answers):
                user_answer = answers[i].get('answer')
                if question['type'] == 'true_false':
                    if user_answer == question['correct_answer']:
                        correct += 1
                else:  # multiple_choice
                    if user_answer == question['correct_answer']:
                        correct += 1
        
        percentage = round((correct / total) * 100) if total > 0 else 0
        passed = percentage >= 60  # 60% passing grade
        
        # Calculate XP reward
        xp_earned = 25 if passed else 15
        
        # Save attempt
        attempt_data = {
            'user_id': user_id,
            'kc_id': kc_id,
            'lesson_part_id': kc.get('lesson_part_id'),
            'answers': answers,
            'score': percentage,
            'correct': correct,
            'total': total,
            'passed': passed,
            'xp_earned': xp_earned,
            'completed_at': datetime.utcnow()
        }
        firestore_service.save_kc_attempt(attempt_data)
        
        # Award XP if passed and update streak
        if passed:
            firestore_service.award_xp(user_id, xp_earned)
            
            # Update streak for meaningful learning activity
            new_streak = firestore_service.record_learning_activity(user_id, 'knowledge_check')
            
            # Mark lesson as complete
            lesson_id = kc.get('lesson_id')
            if lesson_id:
                firestore_service.mark_lesson_complete(user_id, lesson_id)
            
            # Check and award badges
            from utils.helpers import get_badge_info
            
            # KC completion badge
            badge_info = get_badge_info('kc_complete')
            firestore_service.check_and_award_badge(user_id, 'kc_complete', badge_info['name'], badge_info['description'])
            
            # High score badge (90%+)
            if percentage >= 90:
                badge_info = get_badge_info('kc_high_score')
                firestore_service.check_and_award_badge(user_id, 'kc_high_score', badge_info['name'], badge_info['description'])
            
            # Perfect score badge
            if percentage == 100:
                badge_info = get_badge_info('kc_perfect')
                firestore_service.check_and_award_badge(user_id, 'kc_perfect', badge_info['name'], badge_info['description'])
            
            # Streak badges
            if new_streak >= 3:
                badge_info = get_badge_info('streak_3')
                firestore_service.check_and_award_badge(user_id, 'streak_3', badge_info['name'], badge_info['description'])
            if new_streak >= 7:
                badge_info = get_badge_info('streak_7')
                firestore_service.check_and_award_badge(user_id, 'streak_7', badge_info['name'], badge_info['description'])
            if new_streak >= 14:
                badge_info = get_badge_info('streak_14')
                firestore_service.check_and_award_badge(user_id, 'streak_14', badge_info['name'], badge_info['description'])
            if new_streak >= 30:
                badge_info = get_badge_info('streak_30')
                firestore_service.check_and_award_badge(user_id, 'streak_30', badge_info['name'], badge_info['description'])
            
            # XP milestone badges
            user = firestore_service.get_user(user_id)
            user_xp = user.get('xp', 0)
            if user_xp >= 50:
                badge_info = get_badge_info('xp_50')
                firestore_service.check_and_award_badge(user_id, 'xp_50', badge_info['name'], badge_info['description'])
            if user_xp >= 100:
                badge_info = get_badge_info('xp_100')
                firestore_service.check_and_award_badge(user_id, 'xp_100', badge_info['name'], badge_info['description'])
            if user_xp >= 150:
                badge_info = get_badge_info('xp_150')
                firestore_service.check_and_award_badge(user_id, 'xp_150', badge_info['name'], badge_info['description'])
            
            # Rank badges
            from utils.helpers import calculate_rank
            user_rank = calculate_rank(user_xp)
            if user_rank == 'Learner':
                badge_info = get_badge_info('rank_learner')
                firestore_service.check_and_award_badge(user_id, 'rank_learner', badge_info['name'], badge_info['description'])
            elif user_rank == 'Achiever':
                badge_info = get_badge_info('rank_achiever')
                firestore_service.check_and_award_badge(user_id, 'rank_achiever', badge_info['name'], badge_info['description'])
            elif user_rank == 'Math Master':
                badge_info = get_badge_info('rank_master')
                firestore_service.check_and_award_badge(user_id, 'rank_master', badge_info['name'], badge_info['description'])
        
        return jsonify({
            'success': True,
            'score': percentage,
            'correct': correct,
            'total': total,
            'passed': passed,
            'xp_earned': xp_earned
        })
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@quizzes_bp.route('/pretest/<module_id>')
@login_required
def pretest(module_id):
    """Take pre-test"""
    test = firestore_service.get_pretest(module_id)
    if not test:
        return render_template('errors/404.html'), 404
    
    return render_template('quizzes/pretest.html', test=test)

@quizzes_bp.route('/api/pretest/<test_id>/save-answer', methods=['POST'])
@login_required
def save_pretest_answer(test_id):
    """Save pre-test answer"""
    user_id = session.get('user_id')
    data = request.json
    
    try:
        firestore_service.save_pretest_answer(user_id, test_id, data)
        return jsonify({'success': True, 'message': 'Answer saved'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@quizzes_bp.route('/api/pretest/<test_id>/submit', methods=['POST'])
@login_required
def submit_pretest(test_id):
    """Submit pre-test and calculate score.
    The pre-test is MANDATORY and diagnostic — the attempt is always saved
    and the student always proceeds, regardless of score.
    """
    user_id = session.get('user_id')
    data = request.json

    try:
        test = firestore_service.get_pretest_by_id(test_id)
        if not test:
            return jsonify({'success': False, 'message': 'Test not found'}), 404

        # ── Score calculation ───────────────────────────────────────────────
        answers = data.get('answers', [])
        correct = 0
        total = len(test['questions'])

        for i, question in enumerate(test['questions']):
            if i < len(answers):
                user_answer = answers[i].get('answer')
                correct_ans = question.get('correct_answer')
                if question.get('type') == 'true_false':
                    if user_answer == correct_ans:
                        correct += 1
                else:   # multiple_choice
                    # correct_answer may be stored as int index or string label
                    try:
                        if int(user_answer) == int(correct_ans):
                            correct += 1
                    except (TypeError, ValueError):
                        if user_answer == correct_ans:
                            correct += 1

        percentage = round((correct / total) * 100) if total > 0 else 0
        passed = percentage >= test.get('passing_score', 60)

        # ── Always save attempt (pass or fail — it's a pre-test) ────────────
        attempt_data = {
            'user_id': user_id,
            'test_id': test_id,
            'test_type': 'pretest',
            'module_id': test.get('module_id'),
            'answers': answers,
            'score': percentage,
            'correct': correct,
            'total': total,
            'passed': passed,
            'completed_at': datetime.utcnow(),
        }
        attempt_id = firestore_service.save_test_attempt(attempt_data)

        # ── Streak — counts as a meaningful activity regardless of score ────
        new_streak = firestore_service.record_learning_activity(user_id, 'pretest')

        # ── Badges ──────────────────────────────────────────────────────────
        from utils.helpers import get_badge_info

        # Completion badge — awarded to everyone who finishes the pre-test
        bi = get_badge_info('pretest_complete')
        firestore_service.check_and_award_badge(
            user_id, 'pretest_complete', bi['name'], bi['description'])

        if percentage >= 80:
            bi = get_badge_info('pretest_high_score')
            firestore_service.check_and_award_badge(
                user_id, 'pretest_high_score', bi['name'], bi['description'])

        if percentage == 100:
            bi = get_badge_info('pretest_perfect')
            firestore_service.check_and_award_badge(
                user_id, 'pretest_perfect', bi['name'], bi['description'])

        # Streak badges
        for days, key in [(3, 'streak_3'), (7, 'streak_7'),
                          (14, 'streak_14'), (30, 'streak_30')]:
            if new_streak >= days:
                bi = get_badge_info(key)
                firestore_service.check_and_award_badge(
                    user_id, key, bi['name'], bi['description'])

        return jsonify({
            'success': True,
            'score': percentage,
            'correct': correct,
            'total': total,
            'passed': passed,          # informational only — student always proceeds
            'attempt_id': attempt_id,
        })

    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@quizzes_bp.route('/pretest/<module_id>/review')
@login_required
def pretest_review(module_id):
    """Review pre-test results — always accessible after submission."""
    user_id = session.get('user_id')

    # Load the pre-test definition
    test = firestore_service.get_pretest(module_id)
    if not test:
        from flask import abort
        abort(404)

    # Load the student's attempt
    attempt = firestore_service.get_pretest_attempt_by_module(user_id, module_id)
    if not attempt:
        from flask import flash, redirect, url_for
        flash('You have not taken the pre-test yet.', 'warning')
        return redirect(url_for('quizzes.pretest', module_id=module_id))

    # Build a per-question review list
    questions = test.get('questions', [])
    student_answers = attempt.get('answers', [])
    review = []
    for i, q in enumerate(questions):
        student_ans = student_answers[i].get('answer') if i < len(student_answers) else None
        correct_ans = q.get('correct_answer')
        try:
            is_correct = int(student_ans) == int(correct_ans)
        except (TypeError, ValueError):
            is_correct = student_ans == correct_ans
        review.append({
            'number': i + 1,
            'question': q.get('question'),
            'options': q.get('options', []),
            'student_answer': student_ans,
            'correct_answer': correct_ans,
            'is_correct': is_correct,
            'explanation': q.get('explanation', ''),
        })

    return render_template(
        'quizzes/pretest_review.html',
        test=test,
        attempt=attempt,
        review=review,
        module_id=module_id,
    )


@quizzes_bp.route('/posttest/<module_id>')
@login_required
def posttest(module_id):
    """Take post-test"""
    test = firestore_service.get_posttest(module_id)
    if not test:
        return render_template('errors/404.html'), 404
    
    return render_template('quizzes/posttest.html', test=test)


@quizzes_bp.route('/posttest/<module_id>/review')
@login_required
def posttest_review(module_id):
    """Review post-test results with full answer key and pre/post comparison."""
    user_id = session.get('user_id')

    # Load the post-test definition
    test = firestore_service.get_posttest(module_id)
    if not test:
        from flask import abort
        abort(404)

    # Load the student's post-test attempt
    attempt = firestore_service.get_posttest_attempt_by_module(user_id, module_id)
    if not attempt:
        from flask import flash, redirect, url_for
        flash('You have not taken the post-test yet.', 'warning')
        return redirect(url_for('quizzes.posttest', module_id=module_id))

    # Load pre-test score for comparison
    pretest_attempt = firestore_service.get_pretest_attempt_by_module(user_id, module_id)
    pretest_score = pretest_attempt.get('score') if pretest_attempt else None

    # Build a per-question review list (WITH CORRECT ANSWERS)
    questions = test.get('questions', [])
    student_answers = attempt.get('answers', [])
    review = []
    for i, q in enumerate(questions):
        student_ans = student_answers[i].get('answer') if i < len(student_answers) else None
        correct_ans = q.get('correct_answer')
        try:
            is_correct = int(student_ans) == int(correct_ans)
        except (TypeError, ValueError):
            is_correct = student_ans == correct_ans
        review.append({
            'number': i + 1,
            'question': q.get('question'),
            'options': q.get('options', []),
            'student_answer': student_ans,
            'correct_answer': correct_ans,
            'is_correct': is_correct,
            'explanation': q.get('explanation', ''),
        })

    return render_template(
        'quizzes/posttest_review.html',
        test=test,
        attempt=attempt,
        review=review,
        module_id=module_id,
        pretest_score=pretest_score,
    )


@quizzes_bp.route('/api/posttest/<test_id>/save-answer', methods=['POST'])
@login_required
def save_posttest_answer(test_id):
    """Save post-test answer"""
    user_id = session.get('user_id')
    data = request.json
    
    try:
        firestore_service.save_posttest_answer(user_id, test_id, data)
        return jsonify({'success': True, 'message': 'Answer saved'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@quizzes_bp.route('/api/posttest/<test_id>/submit', methods=['POST'])
@login_required
def submit_posttest(test_id):
    """Submit post-test and calculate score. Awards badges and compares with pre-test."""
    user_id = session.get('user_id')
    data = request.json

    try:
        test = firestore_service.get_posttest_by_id(test_id)
        if not test:
            return jsonify({'success': False, 'message': 'Test not found'}), 404

        # ── Score calculation ───────────────────────────────────────────────
        answers = data.get('answers', [])
        correct = 0
        total = len(test['questions'])

        for i, question in enumerate(test['questions']):
            if i < len(answers):
                user_answer = answers[i].get('answer')
                correct_ans = question.get('correct_answer')
                if question.get('type') == 'true_false':
                    if user_answer == correct_ans:
                        correct += 1
                else:   # multiple_choice
                    try:
                        if int(user_answer) == int(correct_ans):
                            correct += 1
                    except (TypeError, ValueError):
                        if user_answer == correct_ans:
                            correct += 1

        percentage = round((correct / total) * 100) if total > 0 else 0
        passed = percentage >= test.get('passing_score', 60)

        # ── Save attempt ────────────────────────────────────────────────────
        attempt_data = {
            'user_id': user_id,
            'test_id': test_id,
            'test_type': 'posttest',
            'module_id': test.get('module_id'),
            'answers': answers,
            'score': percentage,
            'correct': correct,
            'total': total,
            'passed': passed,
            'completed_at': datetime.utcnow(),
        }
        attempt_id = firestore_service.save_test_attempt(attempt_data)

        # ── Streak ──────────────────────────────────────────────────────────
        new_streak = firestore_service.record_learning_activity(user_id, 'posttest')

        # ── Badges ──────────────────────────────────────────────────────────
        from utils.helpers import get_badge_info

        bi = get_badge_info('posttest_complete')
        firestore_service.check_and_award_badge(
            user_id, 'posttest_complete', bi['name'], bi['description'])

        if percentage >= 80:
            bi = get_badge_info('posttest_high_score')
            firestore_service.check_and_award_badge(
                user_id, 'posttest_high_score', bi['name'], bi['description'])

        if percentage == 100:
            bi = get_badge_info('posttest_perfect')
            firestore_service.check_and_award_badge(
                user_id, 'posttest_perfect', bi['name'], bi['description'])

        # Streak badges
        for days, key in [(3, 'streak_3'), (7, 'streak_7'),
                          (14, 'streak_14'), (30, 'streak_30')]:
            if new_streak >= days:
                bi = get_badge_info(key)
                firestore_service.check_and_award_badge(
                    user_id, key, bi['name'], bi['description'])

        return jsonify({
            'success': True,
            'score': percentage,
            'correct': correct,
            'total': total,
            'passed': passed,
            'attempt_id': attempt_id,
        })

    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500
