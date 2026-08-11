"""List all users in the database"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from services.firestore import firestore_service

print("=" * 60)
print("ALL USERS IN DATABASE")
print("=" * 60)

users = firestore_service.db.collection('users').stream()
for doc in users:
    data = doc.to_dict()
    print(f"\nID: {doc.id}")
    print(f"  Username: {data.get('username', 'N/A')}")
    print(f"  Email: {data.get('email', 'N/A')}")
    print(f"  Role: {data.get('role', 'N/A')}")
    print(f"  XP: {data.get('xp', 0)}")

print("\n" + "=" * 60)
