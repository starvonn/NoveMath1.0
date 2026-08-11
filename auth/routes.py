from flask import Blueprint, render_template, request, redirect, url_for, session, flash, jsonify
from services.firebase_auth import auth_service
from services.firestore import firestore_service
from datetime import datetime

auth_bp = Blueprint('auth', __name__)


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """User login"""
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')

        if not email or not password:
            flash('Please provide email and password', 'danger')
            return render_template('auth/login.html')

        result = auth_service.verify_user(email, password)

        if result['success']:
            session['user_id']    = result['user_id']
            session['user_email'] = result['user_data']['email']
            session['user_role']  = result['user_data']['role']
            session['username']   = result['user_data']['username']

            flash(f"Welcome back, {result['user_data']['username']}!", 'success')

            if result['user_data']['role'] == 'admin':
                return redirect(url_for('admin.dashboard'))
            return redirect(url_for('dashboard.index'))
        else:
            flash(result['error'], 'danger')
            return render_template('auth/login.html')

    if 'user_id' in session:
        return redirect(url_for('dashboard.index'))

    return render_template('auth/login.html')


@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    """User registration — no OTP, account created immediately"""
    if request.method == 'POST':
        username         = request.form.get('username')
        email            = request.form.get('email')
        password         = request.form.get('password')
        confirm_password = request.form.get('confirm_password')

        # Basic validation
        if not all([username, email, password, confirm_password]):
            flash('All fields are required', 'danger')
            return render_template('auth/register.html')

        if password != confirm_password:
            flash('Passwords do not match', 'danger')
            return render_template('auth/register.html')

        if len(password) < 6:
            flash('Password must be at least 6 characters', 'danger')
            return render_template('auth/register.html')

        # Duplicate email check
        existing_user = firestore_service.get_user_by_email(email)
        if existing_user:
            flash('Email already registered', 'danger')
            return render_template('auth/register.html')

        # Create account
        result = auth_service.create_user(
            email=email,
            password=password,
            username=username,
            role='student'
        )

        if result['success']:
            flash('Account created! You can now log in.', 'success')
            return redirect(url_for('auth.login'))
        else:
            flash(result['error'], 'danger')
            return render_template('auth/register.html')

    return render_template('auth/register.html')


@auth_bp.route('/logout')
def logout():
    """User logout"""
    username = session.get('username', 'User')
    session.clear()
    flash(f'Goodbye, {username}!', 'info')
    return redirect(url_for('auth.login'))


@auth_bp.route('/forgot-password', methods=['GET', 'POST'])
def forgot_password():
    """Forgot password"""
    if request.method == 'POST':
        flash('Password reset is not available yet. Please contact your administrator.', 'info')
        return redirect(url_for('auth.login'))
    return render_template('auth/forgot_password.html')
