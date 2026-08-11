"""Check module IDs to make sure they match"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from services.firestore import firestore_service

print("=" * 70)
print("MODULE IDs CHECK")
print("=" * 70)

# Get modules
modules = firestore_service.get_all_modules()
print(f"\nModules in database:")
for module in modules:
    print(f"  ID: {module['id']}")
    print(f"  Title: {module['title']}")
    print(f"  Order: {module.get('order')}")
    print()

# Get pretest attempts
print("=" * 70)
print("Pre-test attempts and their module IDs:")
print("=" * 70)
pretest_docs = firestore_service.db.collection('pretest_attempts').stream()
for doc in pretest_docs:
    data = doc.to_dict()
    print(f"\nAttempt ID: {doc.id}")
    print(f"  User ID: {data.get('user_id')}")
    print(f"  Module ID: {data.get('module_id')}")
    print(f"  Score: {data.get('score')}, Correct: {data.get('correct')}/{data.get('total')}")
    
    # Try to get user info
    user = firestore_service.get_user(data.get('user_id'))
    if user:
        print(f"  Student: {user.get('username')}")

print("\n" + "=" * 70)
