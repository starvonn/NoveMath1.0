"""Test the get_pretest_attempt_by_module function"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from services.firestore import firestore_service

print("=" * 70)
print("TESTING get_pretest_attempt_by_module()")
print("=" * 70)

user_id = "BIKG3APsHRY6kxjyxrPPOW12eKn1"  # Kirby
module_id = "fFqEport4Ed5lpyPAguf"  # Solving Quadratic Equations

print(f"\nFetching pre-test for:")
print(f"  User ID: {user_id}")
print(f"  Module ID: {module_id}")

result = firestore_service.get_pretest_attempt_by_module(user_id, module_id)

print(f"\nResult: {result}")

if result:
    print(f"\n✅ SUCCESS! Found pre-test attempt:")
    print(f"  Score: {result.get('score')}")
    print(f"  Correct: {result.get('correct')}")
    print(f"  Total: {result.get('total')}")
    print(f"  Completed: {result.get('completed_at')}")
else:
    print(f"\n❌ FAILED! No pre-test attempt found")

print("\n" + "=" * 70)
