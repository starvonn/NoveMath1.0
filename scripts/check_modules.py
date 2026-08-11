"""Check for duplicate modules in Firestore"""
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from dotenv import load_dotenv
load_dotenv()

from services.firestore import firestore_service

def main():
    print("=" * 70)
    print("  CHECKING MODULES IN FIRESTORE")
    print("=" * 70)
    
    modules = firestore_service.get_all_modules()
    
    if not modules:
        print("No modules found.")
        return
    
    print(f"\nFound {len(modules)} module(s):\n")
    
    for i, mod in enumerate(modules, 1):
        print(f"{i}. {mod.get('title', 'Untitled')}")
        print(f"   ID: {mod.get('id', 'N/A')}")
        print(f"   Grade: {mod.get('grade_level', 'N/A')}")
        print(f"   Subject: {mod.get('subject', 'N/A')}")
        print(f"   Published: {mod.get('is_published', False)}")
        print(f"   Lessons: {mod.get('total_lessons', 0)}")
        print()
    
    print("=" * 70)

if __name__ == '__main__':
    main()
