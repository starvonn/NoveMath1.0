"""
Script to initialize Firestore collections and indexes
This ensures all collections have the proper structure
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from dotenv import load_dotenv
load_dotenv()

def init_firestore_collections():
    """Initialize Firestore collections with proper structure"""
    print("=" * 60)
    print("Initializing Firestore Collections")
    print("=" * 60)
    
    try:
        from services.firestore import firestore_service
        from datetime import datetime
        
        print("\nℹ Note: Collections will be created automatically when first document is added")
        print("This script creates placeholder documents to initialize collections\n")
        
        collections_info = {
            'users': 'User accounts and profiles',
            'modules': 'Course modules',
            'lessons': 'Individual lessons within modules',
            'lesson_parts': 'Lesson content split into parts',
            'knowledge_checks': 'Quizzes after each lesson part',
            'knowledge_check_answers': 'Student answers to knowledge checks',
            'pretests': 'Pre-tests for modules',
            'pretest_answers': 'Student answers to pre-tests',
            'posttests': 'Post-tests for modules',
            'posttest_answers': 'Student answers to post-tests',
            'progress': 'Student progress tracking',
            'badges': 'Badges earned by students',
            'announcements': 'System announcements',
            'daily_challenges': 'Daily math challenges',
            'weekly_challenges': 'Weekly challenges and goals'
        }
        
        # Check existing collections
        print("Checking existing collections...")
        db = firestore_service.db
        existing = [col.id for col in db.collections()]
        
        if existing:
            print(f"  Found existing collections: {', '.join(existing)}")
        else:
            print("  No collections found yet")
        
        print("\nCollection Structure:")
        for collection, description in collections_info.items():
            status = "✓ Exists" if collection in existing else "○ Will be created on first use"
            print(f"  {status} - {collection}: {description}")
        
        # Create indexes info
        print("\n" + "=" * 60)
        print("Required Firestore Indexes")
        print("=" * 60)
        print("\nThese indexes must be created manually in Firebase Console:")
        print("Go to: Firestore Database > Indexes > Add Index\n")
        
        indexes = [
            {
                'collection': 'users',
                'fields': [('role', 'Ascending'), ('xp', 'Descending')],
                'purpose': 'Leaderboard queries'
            },
            {
                'collection': 'lessons',
                'fields': [('module_id', 'Ascending'), ('order', 'Ascending')],
                'purpose': 'Get lessons by module in order'
            },
            {
                'collection': 'lesson_parts',
                'fields': [('lesson_id', 'Ascending'), ('order', 'Ascending')],
                'purpose': 'Get lesson parts in order'
            },
            {
                'collection': 'knowledge_check_answers',
                'fields': [('user_id', 'Ascending'), ('knowledge_check_id', 'Ascending')],
                'purpose': 'Get user answers for specific knowledge check'
            },
            {
                'collection': 'modules',
                'fields': [('order', 'Ascending')],
                'purpose': 'Get modules in order'
            }
        ]
        
        for i, index in enumerate(indexes, 1):
            print(f"{i}. Collection: {index['collection']}")
            print(f"   Fields: {', '.join([f'{field} ({order})' for field, order in index['fields']])}")
            print(f"   Purpose: {index['purpose']}\n")
        
        print("=" * 60)
        print("✅ Firestore structure documented")
        print("=" * 60)
        print("\nNext steps:")
        print("1. Create the required indexes in Firebase Console")
        print("2. Run: python scripts/test_firebase.py to verify setup")
        print("3. Run: python app.py to start the application")
        
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        return False
    
    return True

def create_initial_admin():
    """Helper to create an admin user"""
    print("\n" + "=" * 60)
    print("Create Initial Admin User")
    print("=" * 60)
    
    try:
        from services.firebase_auth import auth_service
        
        print("\nThis will create an admin account.")
        print("You can also create a regular account and change role in Firestore.\n")
        
        email = input("Admin email: ")
        password = input("Admin password (min 6 chars): ")
        username = input("Admin username: ")
        
        if not all([email, password, username]):
            print("❌ All fields are required")
            return
        
        if len(password) < 6:
            print("❌ Password must be at least 6 characters")
            return
        
        print("\nCreating admin user...")
        result = auth_service.create_user(email, password, username, role='admin')
        
        if result['success']:
            print(f"✅ Admin user created successfully!")
            print(f"   User ID: {result['user_id']}")
            print(f"   Email: {email}")
            print(f"   Username: {username}")
            print(f"   Role: admin")
            print("\nYou can now login with these credentials!")
        else:
            print(f"❌ Failed to create admin user: {result['error']}")
            
    except Exception as e:
        print(f"❌ Error: {str(e)}")

if __name__ == '__main__':
    init_firestore_collections()
    
    response = input("\nWould you like to create an admin user now? (y/n): ")
    if response.lower() == 'y':
        create_initial_admin()
