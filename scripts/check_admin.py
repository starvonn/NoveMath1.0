"""
Script to check if admin account exists and verify login
"""

import firebase_admin
from firebase_admin import credentials, firestore
import os
from dotenv import load_dotenv
from werkzeug.security import check_password_hash

# Load environment variables
load_dotenv()

# Initialize Firebase Admin
cred_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'firebase-credentials.json')
if not firebase_admin._apps:
    cred = credentials.Certificate(cred_path)
    firebase_admin.initialize_app(cred)

db = firestore.client()

def check_admin_login():
    """Check admin account and test login"""
    
    email = "quinalayomilarose@gmail.com"
    password = "admin123"
    
    print(f"\n{'='*60}")
    print(f"Checking admin account...")
    print(f"{'='*60}\n")
    
    # Get user by email
    users_ref = db.collection('users')
    docs = users_ref.where('email', '==', email).limit(1).stream()
    
    found = False
    for doc in docs:
        found = True
        user_data = doc.to_dict()
        
        print(f"✓ Account found in Firestore!")
        print(f"  User ID: {doc.id}")
        print(f"  Email: {user_data.get('email')}")
        print(f"  Username: {user_data.get('username')}")
        print(f"  Role: {user_data.get('role')}")
        print(f"  XP: {user_data.get('xp', 0)}")
        print(f"  Created: {user_data.get('created_at')}")
        print()
        
        # Test password
        stored_password_hash = user_data.get('password')
        if stored_password_hash:
            if check_password_hash(stored_password_hash, password):
                print(f"✓ Password verification: SUCCESS")
                print(f"  The password '{password}' is correct!")
            else:
                print(f"✗ Password verification: FAILED")
                print(f"  The password '{password}' does not match!")
        else:
            print(f"✗ No password hash found in database!")
        
        print(f"\n{'='*60}\n")
    
    if not found:
        print(f"✗ No account found with email: {email}")
        print(f"\nCreating admin account now...\n")
        
        from werkzeug.security import generate_password_hash
        from datetime import datetime
        
        # Create admin account
        password_hash = generate_password_hash(password)
        
        admin_data = {
            'email': email,
            'password': password_hash,
            'username': 'Admin',
            'role': 'admin',
            'xp': 0,
            'level': 1,
            'streak': 0,
            'created_at': datetime.now(),
            'updated_at': datetime.now(),
            'last_activity_date': None,
            'longest_streak': 0
        }
        
        doc_ref = users_ref.document()
        doc_ref.set(admin_data)
        
        print(f"✓ Admin account created!")
        print(f"  User ID: {doc_ref.id}")
        print(f"  Email: {email}")
        print(f"  Password: {password}")
        print(f"\n{'='*60}\n")

if __name__ == '__main__':
    check_admin_login()
