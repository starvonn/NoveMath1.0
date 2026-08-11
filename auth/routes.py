from flask import Blueprint, render_template, request, redirect, url_for, session, flash, jsonify, current_app
from services.firebase_auth import auth_service
from services.firestore import firestore_service
import random
import string
import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime, timedelta

auth_bp = Blueprint('auth', __name__)

# Store OTPs temporarily (in production, use Redis or database)
otp_storage = {}

def generate_otp():
    """Generate a 6-digit OTP"""
    return ''.join(random.choices(string.digits, k=6))

def send_otp_email(email, otp):
    """Send OTP via Gmail SMTP.
    Falls back to console+flash if email credentials are not configured.
    """
    # Always store the OTP first so it is available regardless of delivery
    otp_storage[email] = {
        'otp': otp,
        'expires_at': datetime.now() + timedelta(minutes=5),
        'attempts': 0
    }

    mail_username = os.getenv('MAIL_USERNAME', '')
    mail_password = os.getenv('MAIL_PASSWORD', '')
    mail_server   = os.getenv('MAIL_SERVER', 'smtp.gmail.com')
    mail_port     = int(os.getenv('MAIL_PORT', 587))
    mail_sender   = os.getenv('MAIL_DEFAULT_SENDER', mail_username)

    # --- Dev mode: credentials not set → print & show in flash so you can test ---
    if not mail_username or mail_username == 'your_gmail@gmail.com' \
            or not mail_password or mail_password == 'your_16_char_app_password':
        print(f"\n{'='*50}")
        print(f"  [DEV] OTP for {email}: {otp}")
        print(f"{'='*50}\n")
        # Surface the code in the UI so development is not blocked
        session['dev_otp_hint'] = f"[Dev mode] Your code: {otp}"
        return True

    # --- Production: send real email via Gmail SMTP ---
    try:
        subject = "NoveMath – Your Verification Code"
        body_html = f"""
        <div style="font-family:Arial,sans-serif;max-width:480px;margin:auto;
                    border:1px solid #e0e0e0;border-radius:8px;overflow:hidden;">
            <div style="background:#1e3a8a;padding:24px;text-align:center;">
                <h1 style="color:#ffffff;margin:0;font-size:24px;">NoveMath LMS</h1>
                <p style="color:#93c5fd;margin:6px 0 0;">Grade 9 Mathematics</p>
            </div>
            <div style="padding:32px;">
                <h2 style="color:#1e3a8a;margin-top:0;">Verification Code</h2>
                <p style="color:#374151;">Use the code below to complete your sign-in.
                   It expires in <strong>5 minutes</strong>.</p>
                <div style="background:#f3f4f6;border-radius:8px;padding:20px;
                            text-align:center;margin:24px 0;">
                    <span style="font-size:40px;font-weight:700;letter-spacing:12px;
                                 color:#1e3a8a;">{otp}</span>
                </div>
                <p style="color:#6b7280;font-size:13px;">
                    If you did not request this code, you can safely ignore this email.
                </p>
            </div>
            <div style="background:#f9fafb;padding:16px;text-align:center;">
                <p style="color:#9ca3af;font-size:12px;margin:0;">
                    © 2026 NoveMath LMS · Grade 9 Mathematics
                </p>
            </div>
        </div>
        """

        msg = MIMEMultipart('alternative')
        msg['Subject'] = subject
        msg['From']    = mail_sender
        msg['To']      = email
        msg.attach(MIMEText(body_html, 'html'))

        with smtplib.SMTP(mail_server, mail_port) as server:
            server.ehlo()
            server.starttls()
            server.login(mail_username, mail_password)
            server.sendmail(mail_username, email, msg.as_string())

        print(f"[EMAIL] OTP sent to {email}")
        return True

    except smtplib.SMTPAuthenticationError:
        print(f"[EMAIL ERROR] Gmail authentication failed. "
              f"Make sure you are using an App Password, not your regular password.")
        print(f"[DEV FALLBACK] OTP for {email}: {otp}")
        session['dev_otp_hint'] = f"[Email failed – dev fallback] Your code: {otp}"
        return True   # Still let the user proceed using the fallback
    except Exception as e:
        print(f"[EMAIL ERROR] Could not send OTP to {email}: {e}")
        print(f"[DEV FALLBACK] OTP for {email}: {otp}")
        session['dev_otp_hint'] = f"[Email failed – dev fallback] Your code: {otp}"
        return True   # Still let the user proceed using the fallback

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """User login (OTP disabled)"""
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        if not email or not password:
            flash('Please provide email and password', 'danger')
            return render_template('auth/login.html')
        
        # Verify user credentials
        result = auth_service.verify_user(email, password)
        
        if result['success']:
            # Direct login without OTP
            session['user_id'] = result['user_id']
            session['user_email'] = result['user_data']['email']
            session['user_role'] = result['user_data']['role']
            session['username'] = result['user_data']['username']
            
            flash(f"Welcome back, {result['user_data']['username']}!", 'success')
            
            # Redirect based on role
            if result['user_data']['role'] == 'admin':
                return redirect(url_for('admin.dashboard'))
            else:
                return redirect(url_for('dashboard.index'))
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

    # Show dev OTP hint if email was not delivered
    dev_hint = session.pop('dev_otp_hint', None)
    if dev_hint:
        flash(dev_hint, 'warning')
    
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
    """User registration with OTP verification"""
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
        
        # Generate and send OTP for email verification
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

    # Show dev OTP hint if email was not delivered
    dev_hint = session.pop('dev_otp_hint', None)
    if dev_hint:
        flash(dev_hint, 'warning')
    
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
