"""
Simple script to create Grade 9 Quadratic Equations Module
Run this after Firebase is set up
"""

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from dotenv import load_dotenv
load_dotenv()

from services.firestore import firestore_service

print("Creating Quadratic Equations Module...")
print("=" * 60)

# CREATE MODULE
module_data = {
    'title': 'Solving Quadratic Equations',
    'grade_level': 9,
    'subject': 'Mathematics',
    'description': 'Master solving quadratic equations using extraction, factoring, completing the square, and the quadratic formula.',
    'order': 1,
    'total_lessons': 4,
    'estimated_hours': 8,
    'xp_reward': 200,
    'difficulty': 'Intermediate',
    'is_published': True
}

module_id = firestore_service.create_module(module_data)
print(f"✓ Module created: {module_id}\n")

# CREATE LESSON 1
print("Creating Lesson 1...")
lesson1_data = {
    'module_id': module_id,
    'title': 'Introduction to Quadratic Equations',
    'description': 'Learn the definition and standard form of quadratic equations',
    'order': 1,
    'parts_count': 2,
    'duration_minutes': 60,
    'xp_reward': 50,
    'is_published': True
}
lesson1_id = firestore_service.create_lesson(lesson1_data)
