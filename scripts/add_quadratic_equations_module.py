"""
Script to add Grade 9 Quadratic Equations Module to Firestore
Based on PDF content provided by user
"""

import sys
import os
from datetime import datetime

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from dotenv import load_dotenv
load_dotenv()

from services.firestore import firestore_service

def create_quadratic_equations_module():
    """Create the complete Quadratic Equations module with lessons and assessments"""
    
    print("=" * 60)
    print("Creating Grade 9 Quadratic Equations Module")
    print("=" * 60)
    
    # Step 1: Create Module
    print("\n[1/6] Creating module...")
    module_data = {
        'title': 'Solving Quadratic Equations',
        'grade_level': 9,
        'subject': 'Mathematics',
        'description': 'Learn to solve quadratic equations using multiple methods: extracting square roots, factoring, completing the square, and using the quadratic formula.',
        'order': 1,
        'total_lessons': 4,
        'estimated_hours': 8,
        'xp_reward': 200,
        'difficulty': 'Intermediate',
        'is_published': True
    }
    
    module_id = firestore_service.create_module(module_data)
    print(f"  ✓ Module created: {module_id}")
    
    # Step 2: Create Lessons
    print("\n[2/6] Creating lessons...")
    lessons = create_lessons(module_id)
    print(f"  ✓ Created {len(lessons)} lessons")

    # Step 3: Create Lesson Parts
    print("\n[3/6] Creating lesson parts...")
    for lesson in lessons:
        parts = create_lesson_parts(lesson['id'], lesson['lesson_num'])
        print(f"  ✓ Lesson {lesson['lesson_num']}: {len(parts)} parts created")
    
    # Step 4: Create Knowledge Checks
    print("\n[4/6] Creating knowledge checks...")
    kc_count = create_knowledge_checks(lessons)
    print(f"  ✓ Created {kc_count} knowledge checks")
    
    # Step 5: Create Pre-Test
    print("\n[5/6] Creating pre-test...")
    pretest_id = create_pretest(module_id)
    print(f"  ✓ Pre-test created: {pretest_id}")
    
    # Step 6: Create Post-Test (same as pre-test)
    print("\n[6/6] Creating post-test...")
    posttest_id = create_posttest(module_id)
    print(f"  ✓ Post-test created: {posttest_id}")
    
    print("\n" + "=" * 60)
    print("✅ Module created successfully!")
    print("=" * 60)
    print(f"\nModule ID: {module_id}")
    print(f"Total Lessons: {len(lessons)}")
    print(f"Knowledge Checks: {kc_count}")
    print(f"Pre-Test ID: {pretest_id}")
    print(f"Post-Test ID: {posttest_id}")
    print("\nStudents can now access this module in the LMS!")

def create_lessons(module_id):
    """Create all lessons for the module"""
    lessons_data = [
        {
            'lesson_num': 1,
            'title': 'Introduction to Quadratic Equations',
            'description': 'Learn what quadratic equations are and their standard form',
            'parts_count': 2,
            'duration_minutes': 60
        },
        {
            'lesson_num': 2,
            'title': 'Solving by Extracting Square Roots',
            'description': 'Solve quadratic equations of the form x² = k by extracting square roots',
            'parts_count': 3,
            'duration_minutes': 90
        },
        {
            'lesson_num': 3,
            'title': 'Solving by Factoring',
            'description': 'Solve quadratic equations by factoring and using the zero product property',
            'parts_count': 3,
            'duration_minutes': 90
        },
        {
            'lesson_num': 4,
            'title': 'Solving by Completing the Square and Quadratic Formula',
            'description': 'Master advanced methods: completing the square and using the quadratic formula',
            'parts_count': 4,
            'duration_minutes': 120
        }
    ]
    
    lessons = []
    for lesson_data in lessons_data:
        lesson = {
            'module_id': module_id,
            'title': lesson_data['title'],
            'description': lesson_data['description'],
            'order': lesson_data['lesson_num'],
            'parts_count': lesson_data['parts_count'],
            'duration_minutes': lesson_data['duration_minutes'],
            'xp_reward': 50,
            'is_published': True
        }
        lesson_id = firestore_service.create_lesson(lesson)
        lessons.append({
            'id': lesson_id,
            'lesson_num': lesson_data['lesson_num'],
            **lesson
        })
    
    return lessons

def create_lesson_parts(lesson_id, lesson_num):
    """Create lesson parts with actual content from PDF"""
    
    if lesson_num == 1:
        # Lesson 1: Introduction to Quadratic Equations
        parts = [
            {
                'order': 1,
                'title': 'What is a Quadratic Equation?',
                'content': """<h2>Quadratic Equations</h2>

<p>A <strong>quadratic equation</strong> in one variable is a mathematical sentence of degree 2 that can be written in the following standard form:</p>

<div class="example-box">
<h3>Standard Form</h3>
<p><strong>ax² + bx + c = 0</strong>, where <strong>a, b,</strong> and <strong>c</strong> are real numbers and <strong>a ≠ 0</strong></p>
</div>

<p>In the equation, <strong>ax²</strong> is the quadratic term, <strong>bx</strong> is the linear term, and <strong>c</strong> is the constant term.</p>

<h3>Example 1:</h3>
<p><strong>2x² + 5x - 3 = 0</strong> is a quadratic equation in standard form with:</p>
<ul>
<li>a = 2</li>
<li>b = 5</li>
<li>c = -3</li>
</ul>

<h3>Example 2:</h3>
<p><strong>3x(x - 2) = 10</strong> is a quadratic equation. However, it is not written in standard form.</p>

<p>To write the equation in standard form, expand the product and make one side of the equation zero:</p>
<p>3x(x - 2) = 10 → 3x² - 6x = 10</p>
<p>3x² - 6x - 10 = 10 - 10</p>
<p>3x² - 6x - 10 = 0</p>

<p>The equation becomes <strong>3x² - 6x - 10 = 0</strong>, which is in standard form.</p>
<p>In this equation: a = 3, b = -6, and c = -10</p>"""
            },
            {
                'order': 2,
                'title': 'Identifying Quadratic Equations',
                'content': """<h2>Identifying Quadratic Equations</h2>

<p>A quadratic equation must have:</p>
<ul>
<li>✓ One variable (usually x)</li>
<li>✓ Highest power of the variable is 2 (x²)</li>
<li>✓ Can be written in the form ax² + bx + c = 0</li>
<li>✓ The coefficient a ≠ 0 (if a = 0, it becomes linear)</li>
</ul>

<h3>Which are Quadratic Equations?</h3>

<table style="width:100%; border-collapse: collapse;">
<tr style="background:#f0f0f0;">
<th style="border:1px solid #ddd; padding:8px;">Equation</th>
<th style="border:1px solid #ddd; padding:8px;">Quadratic?</th>
<th style="border:1px solid #ddd; padding:8px;">Why?</th>
</tr>
<tr>
<td style="border:1px solid #ddd; padding:8px;">3x + 5 = 11</td>
<td style="border:1px solid #ddd; padding:8px;">❌ No</td>
<td style="border:1px solid #ddd; padding:8px;">Linear (degree 1)</td>
</tr>
<tr>
<td style="border:1px solid #ddd; padding:8px;">2x² - 7x + 3 = 0</td>
<td style="border:1px solid #ddd; padding:8px;">✅ Yes</td>
<td style="border:1px solid #ddd; padding:8px;">Degree 2, standard form</td>
</tr>
<tr>
<td style="border:1px solid #ddd; padding:8px;">4x³ - 2 = 0</td>
<td style="border:1px solid #ddd; padding:8px;">❌ No</td>
<td style="border:1px solid #ddd; padding:8px;">Cubic (degree 3)</td>
</tr>
<tr>
<td style="border:1px solid #ddd; padding:8px;">x/2 = 5</td>
<td style="border:1px solid #ddd; padding:8px;">❌ No</td>
<td style="border:1px solid #ddd; padding:8px;">Linear (degree 1)</td>
</tr>
</table>

<div class="note-box">
<h4>📌 Key Point:</h4>
<p>Remember: The defining feature of a quadratic equation is that the highest power of the variable is 2!</p>
</div>"""
            }
        ]
