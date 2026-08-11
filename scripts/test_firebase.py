"""
Script to test Firebase/Firestore connection
Run this after setting up Firebase to verify configuration
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from dotenv import load_dotenv
load_dotenv()

def test_firebase_connection():
    """Test Firebase/Firestore connection"""
    print("=" * 60)
    print("Testing Firebase/Firestore Connection")
    print("=" * 60)
    
    # Test 1: Check environment variables
    print("\n[1/4] Checking environment variables...")
    required_vars = ['FIREBASE_CREDENTIALS_PATH']
    missing_vars = []
    
    for var in required_vars:
        value = os.getenv(var)
        if value:
            print(f"  ✓ {var}: {value}")
        else:
            print(f"  ✗ {var}: NOT SET")
            missing_vars.append(var)
    
    if missing_vars:
        print(f"\n❌ Missing environment variables: {', '.join(missing_vars)}")
        print("Please set them in your .env file")
        return False
    
    # Test 2: Check credentials file
    print("\n[2/4] Checking Firebase credentials file...")
    cred_path = os.getenv('FIREBASE_CREDENTIALS_PATH')
    
    if os.path.exists(cred_path):
        print(f"  ✓ Credentials file found: {cred_path}")
        
        # Check if it's valid JSON
        try:
            import json
            with open(cred_path, 'r') as f:
                cred_data = json.load(f)
                if 'project_id' in cred_data:
                    print(f"  ✓ Project ID: {cred_data['project_id']}")
                else:
                    print("  ✗ Invalid credentials file (missing project_id)")
                    return False
        except json.JSONDecodeError:
            print("  ✗ Invalid JSON in credentials file")
            return False
    else:
        print(f"  ✗ Credentials file not found: {cred_path}")
        print("  Please download from Firebase Console > Project Settings > Service Accounts")
        return False
    
    # Test 3: Initialize Firebase
    print("\n[3/4] Initializing Firebase...")
    try:
        from services.firestore import firestore_service
        print("  ✓ Firebase initialized successfully")
    except Exception as e:
        print(f"  ✗ Failed to initialize Firebase: {str(e)}")
        return False
    
    # Test 4: Test Firestore connection
    print("\n[4/4] Testing Firestore connection...")
    try:
        # Try to access Firestore
        db = firestore_service.db
        print("  ✓ Firestore client created")
        
        # Try a simple query
        collections = db.collections()
        collection_names = [col.id for col in collections]
        print(f"  ✓ Connected to Firestore")
        if collection_names:
            print(f"  ℹ Existing collections: {', '.join(collection_names)}")
        else:
            print("  ℹ No collections yet (will be created automatically)")
    except Exception as e:
        print(f"  ✗ Firestore connection failed: {str(e)}")
        return False
    
    # Success
    print("\n" + "=" * 60)
    print("✅ All tests passed! Firebase is configured correctly.")
    print("=" * 60)
    print("\nNext steps:")
    print("1. Run: python app.py")
    print("2. Register a new account")
    print("3. Set role to 'admin' in Firestore Console")
    print("4. Start using NoveMath LMS!")
    print("\nNote: Firebase Storage is disabled. PDF upload feature not available.")
    return True

def create_sample_data():
    """Create sample data for testing"""
    print("\n" + "=" * 60)
    print("Creating Sample Data")
    print("=" * 60)
    
    try:
        from services.firestore import firestore_service
        
        # Create a sample announcement
        print("\nCreating sample announcement...")
        announcement_id = firestore_service.create_announcement({
            'title': 'Welcome to NoveMath LMS!',
            'content': 'This is a sample announcement. Admins can create announcements from the admin dashboard.'
        })
        print(f"  ✓ Created announcement: {announcement_id}")
        
        # Create a sample daily challenge
        print("\nCreating sample daily challenge...")
        from datetime import datetime
        challenge_id = firestore_service.create_daily_challenge({
            'question': 'What is 5 + 3?',
            'answer': '8',
            'xp_reward': 50,
            'coins_reward': 20
        })
        print(f"  ✓ Created daily challenge: {challenge_id}")
        
        print("\n✅ Sample data created successfully!")
        
    except Exception as e:
        print(f"\n❌ Failed to create sample data: {str(e)}")

if __name__ == '__main__':
    success = test_firebase_connection()
    
    if success:
        response = input("\nWould you like to create sample data? (y/n): ")
        if response.lower() == 'y':
            create_sample_data()
    else:
        print("\n❌ Firebase configuration incomplete. Please fix the issues above.")
        sys.exit(1)
