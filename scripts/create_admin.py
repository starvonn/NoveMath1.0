"""
Script to create an admin account
Email: quinalayomilarose@gmail.com
Password: admin123
"""

import firebase_admin
from firebase_admin import credentials, firestore
import os
from dotenv import load_dotenv
from werkzeug.security import generate_password_hash
from datetime import datetime

# Load environment variables
load_dotenv()

# Initialize Firebase Admin
cred_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'firebase-credentials.json')
if not firebase_admin._apps:
    cred = credentials.Certificate(cred_path)
    firebase_admin.initialize_app(cred)

db = firestore.client()

def create_admin_account():
    """Create admin account"""
    
    email = "quinalayomilarose@gmail.com"
    password = "admin123"
    username = "Admin"
    
    # Check if admin already exists
    users_ref = db.collection('users')
    existing = users_ref.where('email', '==', email).limit(1).stream()
    
    for doc in existing:
        print(f"✗ Admin account already exists with email: {email}")
        print(f"  User ID: {doc.id}")
        print(f"  Username: {doc.to_dict().get('username')}")
        return
    
    # Hash password
    password_hash = generate_password_hash(password)
    
    # Create admin user data
    admin_data = {
        'email': email,
        'password': password_hash,
        'username': username,
        'role': 'admin',
        'xp': 0,
        'level': 1,
        'streak': 0,
        'created_at': datetime.now(),
        'updated_at': datetime.now(),
        'last_activity_date': None,
        'longest_streak': 0
    }
    
    # Add to Firestore
    doc_ref = users_ref.document()
    doc_ref.set(admin_data)
    
    print(f"\n{'='*60}")
    print(f"✓ Admin account created successfully!")
    print(f"{'='*60}")
    print(f"  Email:    {email}")
    print(f"  Password: {password}")
    print(f"  Username: {username}")
    print(f"  Role:     admin")
    print(f"  User ID:  {doc_ref.id}")
    print(f"{'='*60}\n")
    print(f"You can now login at: http://127.0.0.1:5000/login")
    print(f"Admin dashboard: http://127.0.0.1:5000/admin")
    print(f"\n")

if __name__ == '__main__':
    create_admin_account()
