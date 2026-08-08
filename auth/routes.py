from flask import Blueprint, render_template, request, redirect, url_for, session, flash, jsonify
from services.firebase_auth import auth_service
from services.firestore import firestore_service
import random
import string
from datetime import datetime, timedelta

auth_bp = Blueprint('auth', __name__)

# Store OTPs temporarily (in production, use Redis or database)
otp_storage = {}

def generate_otp():
    """Generate a 6-digit OTP"""
    return ''.join(random.choices(string.digits, k=6))

def send_otp_email(email, otp):
    """Send OTP via email (using Firebase or SMTP)"""
    # For now, we'll just print it (in production, send actual email)
    # You can use SendGrid, AWS SES, or Firebase Cloud Functions
    print(f"OTP for {email}: {otp}")
    
    # Store OTP with expiration (5 minutes)
    otp_storage[email] = {
        'otp': otp,
        'expires_at': datetime.now() + timedelta(minutes=5),
        'attempts': 0
    }
    
    return True

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """User login with 2FA"""
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        if not email or not password:
            flash('Please provide email and password', 'danger')
            return render_template('auth/login.html')
        
        # Verify user credentials
        result = auth_service.verify_user(email, password)
        
        if result['success']:
            # Generate and send OTP for login
            otp = generate_otp()
            if send_otp_email(email, otp):
                # Store login data in session temporarily
                session['pending_login'] = {
                    'user_id': result['user_id'],
                    'user_data': result['user_data'],
                    'timestamp': datetime.now().isoformat()
                }
                
                flash('Verification code sent to your email!', 'info')
                return redirect(url_for('auth.verify_login'))
            else:
                flash('Failed to send verification code. Please try again.', 'danger')
                return render_template('auth/login.html')
        else:
            flash(result['error'], 'danger')
            return render_template('auth/login.html')
    
    # GET request
    if 'user_id' in session:
        return redirect(url_for('dashboard.index'))
    
    return render_template('auth/login.html')

@auth_bp.route('/verify-login', methods=['GET', 'POST'])
def verify_login():
    """Login OTP verification"""
    if 'pending_login' not in session:
        flash('No pending login found', 'warning')
        return redirect(url_for('auth.login'))
    
    login_data = session['pending_login']
    email = login_data['user_data']['email']
    
    if request.method == 'POST':
        otp_input = request.form.get('otp', '').strip()
        
        if email not in otp_storage:
            flash('Verification code expired. Please login again.', 'danger')
            session.pop('pending_login', None)
            return redirect(url_for('auth.login'))
        
        otp_data = otp_storage[email]
        
        # Check expiration
        if datetime.now() > otp_data['expires_at']:
            flash('Verification code expired. Please login again.', 'danger')
            del otp_storage[email]
            session.pop('pending_login', None)
            return redirect(url_for('auth.login'))
        
        # Check attempts
        if otp_data['attempts'] >= 3:
            flash('Too many failed attempts. Please login again.', 'danger')
            del otp_storage[email]
            session.pop('pending_login', None)
            return redirect(url_for('auth.login'))
        
        # Verify OTP
        if otp_input == otp_data['otp']:
            # Set session - login successful
            session['user_id'] = login_data['user_id']
            session['user_email'] = login_data['user_data']['email']
            session['user_role'] = login_data['user_data']['role']
            session['username'] = login_data['user_data']['username']
            
            # Clean up
            del otp_storage[email]
            session.pop('pending_login', None)
            
            flash(f"Welcome back, {login_data['user_data']['username']}!", 'success')
            
            # Redirect based on role
            if login_data['user_data']['role'] == 'admin':
                return redirect(url_for('admin.dashboard'))
            else:
                return redirect(url_for('dashboard.index'))
        else:
            # Increment attempts
            otp_data['attempts'] += 1
            remaining = 3 - otp_data['attempts']
            flash(f'Invalid verification code. {remaining} attempts remaining.', 'danger')
            return render_template('auth/verify_login.html', email=email)
    
    return render_template('auth/verify_login.html', email=email)

@auth_bp.route('/resend-login-otp', methods=['POST'])
def resend_login_otp():
    """Resend OTP for login"""
    if 'pending_login' not in session:
        return jsonify({'success': False, 'error': 'No pending login'}), 400
    
    email = session['pending_login']['user_data']['email']
    
    # Generate new OTP
    otp = generate_otp()
    if send_otp_email(email, otp):
        return jsonify({'success': True, 'message': 'Verification code resent!'})
    else:
        return jsonify({'success': False, 'error': 'Failed to send code'}), 500

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    """User registration with 2FA"""
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        
        # Validation
        if not all([username, email, password, confirm_password]):
            flash('All fields are required', 'danger')
            return render_template('auth/register.html')
        
        if password != confirm_password:
            flash('Passwords do not match', 'danger')
            return render_template('auth/register.html')
        
        if len(password) < 6:
            flash('Password must be at least 6 characters', 'danger')
            return render_template('auth/register.html')
        
        # Check if email already exists
        existing_user = firestore_service.get_user_by_email(email)
        if existing_user:
            flash('Email already registered', 'danger')
            return render_template('auth/register.html')
        
        # Generate and send OTP
        otp = generate_otp()
        if send_otp_email(email, otp):
            # Store registration data in session temporarily
            session['pending_registration'] = {
                'username': username,
                'email': email,
                'password': password,
                'timestamp': datetime.now().isoformat()
            }
            
            flash('Verification code sent to your email!', 'info')
            return redirect(url_for('auth.verify_email'))
        else:
            flash('Failed to send verification email. Please try again.', 'danger')
            return render_template('auth/register.html')
    
    return render_template('auth/register.html')

@auth_bp.route('/verify-email', methods=['GET', 'POST'])
def verify_email():
    """Email verification with OTP"""
    if 'pending_registration' not in session:
        flash('No pending registration found', 'warning')
        return redirect(url_for('auth.register'))
    
    reg_data = session['pending_registration']
    email = reg_data['email']
    
    if request.method == 'POST':
        otp_input = request.form.get('otp', '').strip()
        
        if email not in otp_storage:
            flash('Verification code expired. Please register again.', 'danger')
            session.pop('pending_registration', None)
            return redirect(url_for('auth.register'))
        
        otp_data = otp_storage[email]
        
        # Check expiration
        if datetime.now() > otp_data['expires_at']:
            flash('Verification code expired. Please register again.', 'danger')
            del otp_storage[email]
            session.pop('pending_registration', None)
            return redirect(url_for('auth.register'))
        
        # Check attempts
        if otp_data['attempts'] >= 3:
            flash('Too many failed attempts. Please register again.', 'danger')
            del otp_storage[email]
            session.pop('pending_registration', None)
            return redirect(url_for('auth.register'))
        
        # Verify OTP
        if otp_input == otp_data['otp']:
            # Create user account
            result = auth_service.create_user(
                email=reg_data['email'],
                password=reg_data['password'],
                username=reg_data['username'],
                role='student'
            )
            
            if result['success']:
                # Clean up
                del otp_storage[email]
                session.pop('pending_registration', None)
                
                flash('Registration successful! Please login.', 'success')
                return redirect(url_for('auth.login'))
            else:
                flash(result['error'], 'danger')
                return render_template('auth/verify_email.html', email=email)
        else:
            # Increment attempts
            otp_data['attempts'] += 1
            remaining = 3 - otp_data['attempts']
            flash(f'Invalid verification code. {remaining} attempts remaining.', 'danger')
            return render_template('auth/verify_email.html', email=email)
    
    return render_template('auth/verify_email.html', email=email)

@auth_bp.route('/resend-otp', methods=['POST'])
def resend_otp():
    """Resend OTP"""
    if 'pending_registration' not in session:
        return jsonify({'success': False, 'error': 'No pending registration'}), 400
    
    email = session['pending_registration']['email']
    
    # Generate new OTP
    otp = generate_otp()
    if send_otp_email(email, otp):
        return jsonify({'success': True, 'message': 'Verification code resent!'})
    else:
        return jsonify({'success': False, 'error': 'Failed to send code'}), 500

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
        email = request.form.get('email')
        # Implement password reset logic here
        flash('Password reset link has been sent to your email', 'info')
        return redirect(url_for('auth.login'))
    
    return render_template('auth/forgot_password.html')
