"""Check if there are test scores in the database"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from services.firestore import firestore_service

print("=" * 70)
print("CHECKING TEST SCORES DATA")
print("=" * 70)

# Get all students
students = firestore_service.get_all_students()
print(f"\n📚 Found {len(students)} total students")

# Get modules
modules = firestore_service.get_all_modules()
print(f"📖 Found {len(modules)} modules")

# Check pre-test attempts
print("\n" + "=" * 70)
print("PRE-TEST ATTEMPTS")
print("=" * 70)
pretest_docs = firestore_service.db.collection('pretest_attempts').stream()
pretest_list = list(pretest_docs)
print(f"Found {len(pretest_list)} pre-test attempts")

for doc in pretest_list:
    data = doc.to_dict()
    print(f"\nID: {doc.id}")
    print(f"  User ID: {data.get('user_id')}")
    print(f"  Module ID: {data.get('module_id')}")
    print(f"  Test ID: {data.get('test_id')}")
    print(f"  Score: {data.get('score')}")
    print(f"  Completed: {data.get('completed_at')}")
    print(f"  All fields: {list(data.keys())}")

# Check post-test attempts
print("\n" + "=" * 70)
print("POST-TEST ATTEMPTS")
print("=" * 70)
posttest_docs = firestore_service.db.collection('posttest_attempts').stream()
posttest_list = list(posttest_docs)
print(f"Found {len(posttest_list)} post-test attempts")

for doc in posttest_list:
    data = doc.to_dict()
    print(f"\nID: {doc.id}")
    print(f"  User ID: {data.get('user_id')}")
    print(f"  Module ID: {data.get('module_id')}")
    print(f"  Test ID: {data.get('test_id')}")
    print(f"  Score: {data.get('score')}")
    print(f"  Completed: {data.get('completed_at')}")
    print(f"  All fields: {list(data.keys())}")

# Check pretests collection
print("\n" + "=" * 70)
print("PRETESTS COLLECTION")
print("=" * 70)
pretests = firestore_service.db.collection('pretests').stream()
pretest_items = list(pretests)
print(f"Found {len(pretest_items)} pretests defined")
for doc in pretest_items:
    data = doc.to_dict()
    print(f"\nPretest ID: {doc.id}")
    print(f"  Module ID: {data.get('module_id')}")
    print(f"  Questions: {len(data.get('questions', []))}")

# Check posttests collection
print("\n" + "=" * 70)
print("POSTTESTS COLLECTION")
print("=" * 70)
posttests = firestore_service.db.collection('posttests').stream()
posttest_items = list(posttests)
print(f"Found {len(posttest_items)} posttests defined")
for doc in posttest_items:
    data = doc.to_dict()
    print(f"\nPosttest ID: {doc.id}")
    print(f"  Module ID: {data.get('module_id')}")
    print(f"  Questions: {len(data.get('questions', []))}")

print("\n" + "=" * 70)
