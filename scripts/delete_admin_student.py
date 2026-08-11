"""
Script to delete the student account named 'admin'
"""
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from services.firestore import firestore_service

def delete_admin_student():
    """Delete any user with username 'admin' and role 'student'"""
    print("Searching for student accounts named 'admin'...")
    
    # Get all students
    students = firestore_service.get_all_students()
    
    deleted_count = 0
    for student in students:
        if student.get('username', '').lower() == 'admin':
            student_id = student['id']
            email = student.get('email', 'N/A')
            role = student.get('role', 'N/A')
            
            print(f"\nFound student account:")
            print(f"  ID: {student_id}")
            print(f"  Username: {student.get('username')}")
            print(f"  Email: {email}")
            print(f"  Role: {role}")
            
            confirm = input("Delete this account? (yes/no): ")
            if confirm.lower() == 'yes':
                try:
                    # Delete the user document
                    firestore_service.db.collection('users').document(student_id).delete()
                    print(f"✓ Successfully deleted student account: {student.get('username')}")
                    deleted_count += 1
                except Exception as e:
                    print(f"✗ Error deleting account: {str(e)}")
    
    if deleted_count == 0:
        print("\nNo student accounts named 'admin' found or none deleted.")
    else:
        print(f"\n✓ Deleted {deleted_count} student account(s) named 'admin'")

if __name__ == '__main__':
    delete_admin_student()
