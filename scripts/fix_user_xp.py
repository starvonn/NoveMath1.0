"""
Script to manually add missing XP to user account.
User completed 4 lessons (50 XP each = 200 XP) but only has 150 XP.
Adding the missing 50 XP.
"""

import firebase_admin
from firebase_admin import credentials, firestore
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Firebase Admin
cred_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'firebase-credentials.json')
if not firebase_admin._apps:
    cred = credentials.Certificate(cred_path)
    firebase_admin.initialize_app(cred)

db = firestore.client()

def fix_user_xp():
    """Add missing 50 XP to user who completed 4 lessons"""
    
    # Get all users
    users_ref = db.collection('users')
    users = users_ref.stream()
    
    for user_doc in users:
        user_data = user_doc.to_dict()
        user_id = user_doc.id
        current_xp = user_data.get('xp', 0)
        
        print(f"\nUser: {user_data.get('username', 'Unknown')}")
        print(f"Email: {user_data.get('email', 'Unknown')}")
        print(f"Current XP: {current_xp}")
        
        # Check progress to see how many lessons completed
        progress_ref = db.collection('progress').document(user_id)
        progress_doc = progress_ref.get()
        
        if progress_doc.exists:
            progress_data = progress_doc.to_dict()
            completed_lessons = progress_data.get('completed_lessons', [])
            num_lessons = len(completed_lessons)
            print(f"Completed Lessons: {num_lessons}")
            
            # Calculate expected XP (50 per lesson)
            expected_xp = num_lessons * 50
            print(f"Expected XP: {expected_xp}")
            
            # If user has less XP than expected, add the difference
            if current_xp < expected_xp:
                missing_xp = expected_xp - current_xp
                print(f"Missing XP: {missing_xp}")
                
                # Update user XP
                new_xp = current_xp + missing_xp
                users_ref.document(user_id).update({
                    'xp': new_xp
                })
                print(f"✓ Updated XP to: {new_xp}")
            else:
                print("✓ XP is correct")
        else:
            print("No progress found")
    
    print("\n✓ XP fix completed!")

if __name__ == '__main__':
    fix_user_xp()
