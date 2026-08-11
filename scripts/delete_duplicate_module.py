"""Delete the old duplicate Solving Quadratic Equations module"""
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from dotenv import load_dotenv
load_dotenv()

from services.firestore import firestore_service

def main():
    old_module_id = 'B70riqY9tM2E5IMXjDUY'
    
    print("=" * 70)
    print("  DELETING OLD DUPLICATE MODULE")
    print("=" * 70)
    print(f"\nDeleting module ID: {old_module_id}")
    print("This is the OLD 'Solving Quadratic Equations' module.")
    print("The NEW module (fFqEport4Ed5lpyPAguf) has all 30 pre-test questions.\n")
    
    confirm = input("Type 'yes' to confirm deletion: ")
    if confirm.lower() != 'yes':
        print("❌ Cancelled.")
        return
    
    try:
        # Delete module
        firestore_service._db.collection('modules').document(old_module_id).delete()
        print(f"✓ Module deleted: {old_module_id}")
        
        # Also delete associated lessons (if any)
        lessons = firestore_service._db.collection('lessons')\
            .where('module_id', '==', old_module_id)\
            .stream()
        
        lesson_count = 0
        for lesson in lessons:
            lesson.reference.delete()
            lesson_count += 1
        
        if lesson_count > 0:
            print(f"✓ Deleted {lesson_count} associated lessons")
        
        print("\n✅ OLD MODULE DELETED SUCCESSFULLY")
        print("=" * 70)
    except Exception as e:
        print(f"\n❌ Error: {e}")

if __name__ == '__main__':
    main()
