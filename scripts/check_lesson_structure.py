"""
Check the current structure of lessons in Firestore
"""
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from dotenv import load_dotenv
load_dotenv()

from services.firestore import firestore_service

def check_structure():
    print("=" * 70)
    print("  CHECKING LESSON STRUCTURE IN FIRESTORE")
    print("=" * 70)
    print()
    
    # Get module
    modules = firestore_service.get_all_modules()
    if not modules:
        print("❌ No modules found in Firestore!")
        return
    
    module = modules[0]
    module_id = module.get('id')
    print(f"Module: {module.get('title')}")
    print()
    
    # Get all lessons
    lessons = firestore_service.get_lessons_by_module(module_id)
    
    for lesson in lessons:
        lesson_id = lesson.get('id')
        print(f"📚 Lesson {lesson.get('order')}: {lesson.get('title')}")
        
        # Get parts for this lesson
        parts = firestore_service.get_lesson_parts(lesson_id)
        
        for part in parts:
            content_preview = part.get('content', '')[:100].replace('\n', ' ')
            print(f"   Part {part.get('order')}: {part.get('title')}")
            print(f"   Content type: {part.get('content_type', 'lesson')}")
            print(f"   Preview: {content_preview}...")
            print()
        
        print("-" * 70)
        print()

if __name__ == "__main__":
    try:
        check_structure()
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
