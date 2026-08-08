# Two-Factor Authentication (2FA) Setup Guide

## ✅ What's Implemented

### Registration Flow with 2FA:
```
1. User fills registration form
   ↓
2. System generates 6-digit OTP
   ↓
3. OTP sent to user's email
   ↓
4. User enters OTP in verification page
   ↓
5. OTP validated (3 attempts max, 5 min expiry)
   ↓
6. Account created after successful verification
```

## 🎯 Features

### Security Features:
- ✅ 6-digit numeric OTP
- ✅ 5-minute expiration time
- ✅ Maximum 3 verification attempts
- ✅ Email uniqueness check
- ✅ Countdown timer display
- ✅ OTP resend functionality

### User Experience:
- ✅ Beautiful verification page with individual digit inputs
- ✅ Auto-focus next input after entering digit
- ✅ Paste support (paste all 6 digits at once)
- ✅ Backspace navigation between inputs
- ✅ Real-time countdown timer
- ✅ Visual feedback (filled/empty states)

## 📧 Email Integration

### Current Setup (Development):
Right now, OTP codes are **printed to console**:
```python
def send_otp_email(email, otp):
    print(f"OTP for {email}: {otp}")  # ← Printed to terminal
```

### Production Setup Options:

#### Option 1: SendGrid (Recommended)
```python
# Install: pip install sendgrid
import sendgrid
from sendgrid.helpers.mail import Mail, Email, To, Content

def send_otp_email(email, otp):
    sg = sendgrid.SendGridAPIClient(api_key=os.environ.get('SENDGRID_API_KEY'))
    from_email = Email("noreply@novemath.com")
    to_email = To(email)
    subject = "Your NoveMath Verification Code"
    content = Content("text/html", f"""
        <h2>Email Verification</h2>
        <p>Your verification code is:</p>
        <h1 style="font-size: 48px; color: #3b82f6;">{otp}</h1>
        <p>This code expires in 5 minutes.</p>
        <p>If you didn't request this, please ignore this email.</p>
    """)
    mail = Mail(from_email, to_email, subject, content)
    
    try:
        response = sg.client.mail.send.post(request_body=mail.get())
        return True
    except Exception as e:
        print(f"Error sending email: {e}")
        return False
```

**Setup Steps**:
1. Sign up at [SendGrid](https://sendgrid.com/)
2. Get API key
3. Add to `.env`: `SENDGRID_API_KEY=your_key_here`
4. Verify sender email in SendGrid dashboard

#### Option 2: Gmail SMTP
```python
# Install: pip install secure-smtplib
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def send_otp_email(email, otp):
    sender_email = os.environ.get('GMAIL_USER')
    sender_password = os.environ.get('GMAIL_APP_PASSWORD')
    
    message = MIMEMultipart("alternative")
    message["Subject"] = "Your NoveMath Verification Code"
    message["From"] = sender_email
    message["To"] = email
    
    html = f"""
    <html>
      <body>
        <h2>Email Verification</h2>
        <p>Your verification code is:</p>
        <h1 style="font-size: 48px; color: #3b82f6;">{otp}</h1>
        <p>This code expires in 5 minutes.</p>
      </body>
    </html>
    """
    
    part = MIMEText(html, "html")
    message.attach(part)
    
    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(sender_email, sender_password)
            server.sendmail(sender_email, email, message.as_string())
        return True
    except Exception as e:
        print(f"Error: {e}")
        return False
```

**Setup Steps**:
1. Enable 2FA on your Gmail account
2. Generate App Password: [Google Account → Security → App Passwords](https://myaccount.google.com/apppasswords)
3. Add to `.env`:
   ```
   GMAIL_USER=your_email@gmail.com
   GMAIL_APP_PASSWORD=your_16_char_app_password
   ```

#### Option 3: AWS SES
```python
# Install: pip install boto3
import boto3
from botocore.exceptions import ClientError

def send_otp_email(email, otp):
    ses_client = boto3.client(
        'ses',
        region_name='us-east-1',
        aws_access_key_id=os.environ.get('AWS_ACCESS_KEY_ID'),
        aws_secret_access_key=os.environ.get('AWS_SECRET_ACCESS_KEY')
    )
    
    html_body = f"""
    <html>
      <body>
        <h2>Email Verification</h2>
        <p>Your verification code is:</p>
        <h1 style="font-size: 48px; color: #3b82f6;">{otp}</h1>
        <p>This code expires in 5 minutes.</p>
      </body>
    </html>
    """
    
    try:
        response = ses_client.send_email(
            Source='noreply@novemath.com',
            Destination={'ToAddresses': [email]},
            Message={
                'Subject': {'Data': 'Your NoveMath Verification Code'},
                'Body': {'Html': {'Data': html_body}}
            }
        )
        return True
    except ClientError as e:
        print(f"Error: {e}")
        return False
```

**Setup Steps**:
1. Sign up for AWS
2. Verify email in SES console
3. Get access keys from IAM
4. Add to `.env`:
   ```
   AWS_ACCESS_KEY_ID=your_access_key
   AWS_SECRET_ACCESS_KEY=your_secret_key
   ```

## 🗄️ Production OTP Storage

### Current Setup (Development):
```python
otp_storage = {}  # ← In-memory dictionary (cleared on restart)
```

### Production Options:

#### Option 1: Redis (Recommended)
```python
# Install: pip install redis
import redis

redis_client = redis.Redis(
    host=os.environ.get('REDIS_HOST', 'localhost'),
    port=6379,
    decode_responses=True
)

def send_otp_email(email, otp):
    # Store in Redis with 5-minute expiration
    redis_client.setex(
        f"otp:{email}",
        300,  # 5 minutes
        json.dumps({
            'otp': otp,
            'attempts': 0
        })
    )
    # Send email...
```

#### Option 2: Firebase Realtime Database
```python
from firebase_admin import db

def send_otp_email(email, otp):
    ref = db.reference(f'otps/{email.replace(".", "_")}')
    ref.set({
        'otp': otp,
        'expires_at': (datetime.now() + timedelta(minutes=5)).timestamp(),
        'attempts': 0
    })
    # Send email...
```

## 📝 Environment Variables

Add to `.env`:
```env
# Email Service (choose one)
SENDGRID_API_KEY=your_sendgrid_key
# OR
GMAIL_USER=your_gmail@gmail.com
GMAIL_APP_PASSWORD=your_app_password
# OR
AWS_ACCESS_KEY_ID=your_aws_key
AWS_SECRET_ACCESS_KEY=your_aws_secret

# Redis (for production OTP storage)
REDIS_HOST=localhost
REDIS_PORT=6379
```

## 🧪 Testing

### Development Testing:
1. Register a new account
2. Check terminal/console for OTP code
3. Copy the 6-digit code
4. Paste in verification page
5. Account should be created

### Production Testing:
1. Use a real email address
2. Check inbox for verification email
3. Enter OTP code
4. Verify account creation

### Test Cases:
- ✅ Valid OTP → Account created
- ✅ Invalid OTP → Shows error, decrements attempts
- ✅ Expired OTP → Redirects to registration
- ✅ Max attempts (3) → Redirects to registration
- ✅ Resend OTP → New code sent, timer resets
- ✅ Duplicate email → Shows error

## 🎨 UI Features

### Verification Page:
- Large, separated digit inputs
- Auto-focus and auto-advance
- Visual feedback (filled state)
- Backspace navigation
- Paste support
- Countdown timer
- Resend button

### Styling:
- Clean, modern design
- Blue gradient accent
- Smooth animations
- Mobile responsive
- Accessible

## 🔒 Security Best Practices

### Implemented:
- ✅ OTP expiration (5 minutes)
- ✅ Limited attempts (3 max)
- ✅ Email uniqueness check
- ✅ Secure random OTP generation
- ✅ Session-based registration data

### Recommended for Production:
- [ ] Rate limiting (prevent spam)
- [ ] CAPTCHA on registration form
- [ ] IP-based throttling
- [ ] Email validation service
- [ ] Audit logging
- [ ] Password strength requirements
- [ ] Account lockout after multiple failures

## 🚀 Deployment Checklist

Before going live:
1. [ ] Choose email service (SendGrid/Gmail/SES)
2. [ ] Set up email credentials
3. [ ] Choose OTP storage (Redis/Firebase)
4. [ ] Update `send_otp_email()` function
5. [ ] Test with real email addresses
6. [ ] Add rate limiting
7. [ ] Set up monitoring/logging
8. [ ] Update privacy policy
9. [ ] Test on mobile devices
10. [ ] Load test with multiple users

## 📚 Files Modified

1. `auth/routes.py`:
   - Added OTP generation
   - Added 2FA registration flow
   - Added email verification route
   - Added resend OTP endpoint

2. `templates/auth/verify_email.html`:
   - New verification page
   - OTP input fields
   - Timer countdown
   - Resend functionality

3. `services/firestore.py`:
   - Added `get_user_by_email()` function

## 🎯 Next Steps

1. **Test current implementation**:
   ```bash
   python app.py
   # Register → Check console for OTP → Verify
   ```

2. **Choose email service** and update `send_otp_email()`

3. **For production**: Implement Redis/Firebase for OTP storage

4. **Optional enhancements**:
   - Add SMS verification option
   - Add social login (Google, Facebook)
   - Add backup email codes
   - Add account recovery flow

## 💡 Tips

- Start with Gmail SMTP (easiest for testing)
- Move to SendGrid for production (better deliverability)
- Use Redis for OTP storage (fast and auto-expiring)
- Monitor email delivery rates
- Keep OTP expiration short (5 minutes)
- Clear feedback for users on each step
