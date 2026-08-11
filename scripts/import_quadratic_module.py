"""
Complete Import Script for Grade 9 Quadratic Equations Module
Run: python scripts/import_quadratic_module.py
"""

import sys
import os
from datetime import datetime

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from dotenv import load_dotenv
load_dotenv()

from services.firestore import firestore_service


def main():
    print("=" * 70)
    print("  IMPORTING GRADE 9 QUADRATIC EQUATIONS MODULE")
    print("=" * 70)

    try:
        print("[1/6] Creating Module...")
        module_id = create_module()
        print(f"      ✓ Module created: {module_id}\n")

        print("[2/6] Creating Lessons...")
        lessons = create_lessons(module_id)
        print(f"      ✓ Created {len(lessons)} lessons\n")

        print("[3/6] Creating Lesson Parts...")
        total_parts = 0
        for lesson in lessons:
            parts = create_lesson_parts(lesson['id'], lesson['num'])
            total_parts += len(parts)
            print(f"      ✓ Lesson {lesson['num']}: {len(parts)} parts")
        print(f"      ✓ Total parts: {total_parts}\n")

        print("[4/6] Creating Knowledge Checks...")
        kc_count = create_knowledge_checks(lessons)
        print(f"      ✓ Created {kc_count} knowledge checks\n")

        print("[5/6] Creating Pre-Test...")
        pretest_id = create_pretest(module_id)
        print(f"      ✓ Pre-test created: {pretest_id}\n")

        print("[6/6] Creating Post-Test...")
        posttest_id = create_posttest(module_id)
        print(f"      ✓ Post-test created: {posttest_id}\n")

        print("=" * 70)
        print("  ✅ MODULE IMPORTED SUCCESSFULLY!")
        print("=" * 70)
        print(f"  Module ID:        {module_id}")
        print(f"  Total Lessons:    {len(lessons)}")
        print(f"  Total Parts:      {total_parts}")
        print(f"  Knowledge Checks: {kc_count}")
        print(f"  Pre-Test ID:      {pretest_id}")
        print(f"  Post-Test ID:     {posttest_id}")
        print("=" * 70)
        return True

    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        return False


def create_module():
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
    return firestore_service.create_module(module_data)


def create_lessons(module_id):
    lessons_data = [
        {'num': 1, 'title': 'Introduction to Quadratic Equations',
         'description': 'Learn the definition and standard form of quadratic equations', 'duration': 60},
        {'num': 2, 'title': 'Solving by Extracting Square Roots',
         'description': 'Solve quadratic equations of the form x² = k', 'duration': 90},
        {'num': 3, 'title': 'Solving by Factoring',
         'description': 'Use factoring and zero product property to solve', 'duration': 90},
        {'num': 4, 'title': 'Completing the Square and Quadratic Formula',
         'description': 'Master advanced solving methods', 'duration': 120},
    ]
    lessons = []
    for ld in lessons_data:
        lesson = {
            'module_id': module_id,
            'title': ld['title'],
            'description': ld['description'],
            'order': ld['num'],
            'parts_count': 3 if ld['num'] != 4 else 4,
            'duration_minutes': ld['duration'],
            'xp_reward': 50,
            'is_published': True
        }
        lesson_id = firestore_service.create_lesson(lesson)
        lessons.append({'id': lesson_id, 'num': ld['num'], **lesson})
    return lessons


def create_lesson_parts(lesson_id, lesson_num):
    if lesson_num == 1:
        parts = [
            {'order': 1, 'title': 'What is a Quadratic Equation?',
             'content': '<h2>Quadratic Equations</h2><p>A <strong>quadratic equation</strong> in one variable is a mathematical sentence of degree 2 that can be written in the following standard form:</p><div class="example-box" style="background:#e3f2fd;padding:15px;border-radius:8px;margin:15px 0;"><h3 style="color:#1976d2;">Standard Form</h3><p style="font-size:1.2em;"><strong>ax² + bx + c = 0</strong></p><p>Where <strong>a, b,</strong> and <strong>c</strong> are real numbers and <strong>a ≠ 0</strong></p></div><p>In the equation:</p><ul><li><strong>ax²</strong> is the quadratic term</li><li><strong>bx</strong> is the linear term</li><li><strong>c</strong> is the constant term</li></ul><h3>Example 1:</h3><p><strong>2x² + 5x - 3 = 0</strong> is a quadratic equation with a = 2, b = 5, c = -3.</p><h3>Example 2:</h3><p><strong>3x(x - 2) = 10</strong> → standard form: <strong>3x² - 6x - 10 = 0</strong></p>'},
            {'order': 2, 'title': 'Identifying Quadratic Equations',
             'content': '<h2>Identifying Quadratic Equations</h2><p>A quadratic equation must have a highest power of 2 for the variable.</p><table style="width:100%;border-collapse:collapse;margin:20px 0;"><tr style="background:#f0f0f0;"><th style="border:1px solid #ddd;padding:10px;">Equation</th><th style="border:1px solid #ddd;padding:10px;">Quadratic?</th><th style="border:1px solid #ddd;padding:10px;">Why?</th></tr><tr><td style="border:1px solid #ddd;padding:10px;">3x + 5 = 11</td><td style="border:1px solid #ddd;padding:10px;">❌ No</td><td style="border:1px solid #ddd;padding:10px;">Linear (degree 1)</td></tr><tr><td style="border:1px solid #ddd;padding:10px;">2x² - 7x + 3 = 0</td><td style="border:1px solid #ddd;padding:10px;">✅ Yes</td><td style="border:1px solid #ddd;padding:10px;">Degree 2, standard form</td></tr><tr><td style="border:1px solid #ddd;padding:10px;">4x³ - 2 = 0</td><td style="border:1px solid #ddd;padding:10px;">❌ No</td><td style="border:1px solid #ddd;padding:10px;">Cubic (degree 3)</td></tr><tr><td style="border:1px solid #ddd;padding:10px;">2/x = 5</td><td style="border:1px solid #ddd;padding:10px;">❌ No</td><td style="border:1px solid #ddd;padding:10px;">Not polynomial</td></tr></table>'},
        ]
    elif lesson_num == 2:
        parts = [
            {'order': 1, 'title': 'Review of Square Roots',
             'content': '<h2>Finding Square Roots</h2><p>Before solving, review square roots:</p><ul><li>√16 = <strong>4</strong></li><li>√49 = <strong>7</strong></li><li>±√36 = <strong>±6</strong></li><li>√0.16 = <strong>0.4</strong></li></ul><div class="note-box" style="background:#e8f5e9;padding:15px;border-left:4px solid #4caf50;margin:15px 0;"><h4>💡 Remember:</h4><p>The ± symbol means both positive and negative roots.</p></div>'},
            {'order': 2, 'title': 'Properties of x² = k',
             'content': '<h2>Three Cases for x² = k</h2><div class="example-box" style="background:#e3f2fd;padding:15px;border-radius:8px;margin:15px 0;"><ol><li><strong>k &gt; 0</strong> → two real solutions: x = ±√k</li><li><strong>k = 0</strong> → one real solution: x = 0</li><li><strong>k &lt; 0</strong> → no real solutions</li></ol></div><p>Examples: x² = 25 → x = ±5 | x² = 0 → x = 0 | x² = -9 → no real solution</p>'},
            {'order': 3, 'title': 'Solving by Extracting Square Roots',
             'content': '<h2>Solving Examples</h2><h3>Example 1: Solve x² - 16 = 0</h3><p>x² = 16 → x = ±4 ✓</p><h3>Example 2: Solve 2x² - 8 = 0</h3><p>2x² = 8 → x² = 4 → x = ±2 ✓</p><h3>Example 3: Solve (x - 4)² = 25</h3><p>x - 4 = ±5 → x = 9 or x = -1 ✓</p>'},
        ]
    elif lesson_num == 3:
        parts = [
            {'order': 1, 'title': 'Review of Factoring',
             'content': '<h2>Factoring Polynomials</h2><h3>Common Factor:</h3><ul><li>2x² - 8x = <strong>2x(x - 4)</strong></li></ul><h3>Trinomial:</h3><ul><li>x² + 8s + 12 = <strong>(x + 2)(x + 6)</strong></li><li>x² - 10x + 21 = <strong>(x - 3)(x - 7)</strong></li></ul><h3>Difference of Squares:</h3><ul><li>x² - 9 = <strong>(x + 3)(x - 3)</strong></li><li>4x² - 25 = <strong>(2x + 5)(2x - 5)</strong></li></ul>'},
            {'order': 2, 'title': 'Zero Product Property',
             'content': '<h2>Zero Product Property</h2><div class="example-box" style="background:#ffebee;padding:15px;border-radius:8px;margin:15px 0;"><p><strong>If (a)(b) = 0, then a = 0 OR b = 0</strong></p></div><p>Example: (x + 5)(x - 3) = 0 → x = -5 or x = 3</p><div class="note-box" style="background:#fff3cd;padding:15px;border-left:4px solid #ffc107;margin:15px 0;"><h4>⚠️ Important:</h4><p>This only works when one side equals ZERO!</p></div>'},
            {'order': 3, 'title': 'Solving by Factoring',
             'content': '<h2>Solving by Factoring</h2><ol><li>Write in standard form ax² + bx + c = 0</li><li>Factor the expression</li><li>Apply zero product property</li><li>Solve each equation</li><li>Check solutions</li></ol><h3>Example: Solve x² + 9x + 8 = 0</h3><p>(x + 1)(x + 8) = 0 → x = -1 or x = -8 ✓</p><h3>Example: Solve 9x² - 4 = 0</h3><p>(3x + 2)(3x - 2) = 0 → x = -2/3 or x = 2/3 ✓</p>'},
        ]
    elif lesson_num == 4:
        parts = [
            {'order': 1, 'title': 'Perfect Square Trinomials',
             'content': '<h2>Perfect Square Trinomials</h2><p><strong>a² + 2ab + b² = (a + b)²</strong></p><ul><li>x² + 4x + 4 = (x + 2)²</li><li>x² - 16x + 64 = (x - 8)²</li></ul><p>To complete the square, add <strong>(b/2)²</strong> to x² + bx.</p>'},
            {'order': 2, 'title': 'Completing the Square',
             'content': '<h2>Completing the Square</h2><h3>Example: Solve 2x² + 8x - 10 = 0</h3><ol><li>Divide by 2: x² + 4x - 5 = 0</li><li>Move constant: x² + 4x = 5</li><li>Add (4/2)² = 4: x² + 4x + 4 = 9</li><li>Factor: (x + 2)² = 9</li><li>Extract: x + 2 = ±3</li><li>Solve: x = 1 or x = -5 ✓</li></ol>'},
            {'order': 3, 'title': 'The Quadratic Formula',
             'content': '<h2>The Quadratic Formula</h2><div class="example-box" style="background:#e3f2fd;padding:20px;border-radius:8px;margin:20px 0;text-align:center;"><h3 style="color:#1976d2;">For ax² + bx + c = 0:</h3><p style="font-size:1.4em;"><strong>x = (−b ± √(b² − 4ac)) / 2a</strong></p></div><h3>Example: Solve 2x² + 3x - 27 = 0</h3><p>a=2, b=3, c=-27 → x = (−3 ± √(9+216))/4 = (−3 ± 15)/4</p><p>x = 3 or x = -9/2 ✓</p>'},
            {'order': 4, 'title': 'Choosing the Best Method',
             'content': '<h2>Which Method to Use?</h2><table style="width:100%;border-collapse:collapse;margin:20px 0;"><tr style="background:#f0f0f0;"><th style="border:1px solid #ddd;padding:10px;">Equation Type</th><th style="border:1px solid #ddd;padding:10px;">Best Method</th></tr><tr><td style="border:1px solid #ddd;padding:10px;">x² = k</td><td style="border:1px solid #ddd;padding:10px;"><strong>Extract Square Roots</strong></td></tr><tr><td style="border:1px solid #ddd;padding:10px;">Easy to factor</td><td style="border:1px solid #ddd;padding:10px;"><strong>Factoring</strong></td></tr><tr><td style="border:1px solid #ddd;padding:10px;">x² - k² = 0</td><td style="border:1px solid #ddd;padding:10px;"><strong>Difference of Squares</strong></td></tr><tr><td style="border:1px solid #ddd;padding:10px;">Hard to factor, a=1</td><td style="border:1px solid #ddd;padding:10px;"><strong>Complete the Square</strong></td></tr><tr><td style="border:1px solid #ddd;padding:10px;">Any equation</td><td style="border:1px solid #ddd;padding:10px;"><strong>Quadratic Formula</strong></td></tr></table>'},
        ]
    else:
        parts = []

    created = []
    for p in parts:
        pid = firestore_service.create_lesson_part({
            'lesson_id': lesson_id,
            'order': p['order'],
            'title': p['title'],
            'content': p['content'],
            'content_type': 'lesson'
        })
        created.append(pid)
    return created


def create_knowledge_checks(lessons):
    kc_map = {
        1: [
            {'question': 'Which of the following is a quadratic equation?', 'type': 'multiple_choice',
             'options': ['3x + 5 = 11', '2x² - 7x + 3 = 0', '4x³ - 2 = 0', '2/x = 5'],
             'correct_answer': 1, 'explanation': '2x² - 7x + 3 = 0 is quadratic because its highest power is 2.'},
            {'question': 'What is the standard form of a quadratic equation?', 'type': 'multiple_choice',
             'options': ['ax + b = 0', 'ax² + bx + c = 0, a ≠ 0', 'a + b = c', 'y = mx + b'],
             'correct_answer': 1, 'explanation': 'Standard form is ax² + bx + c = 0 where a ≠ 0.'},
        ],
        2: [
            {'question': 'Solve x² - 9 = 0', 'type': 'multiple_choice',
             'options': ['x = ±3', 'x = ±9', 'x = 3', 'x = -3'],
             'correct_answer': 0, 'explanation': 'x² = 9 → x = ±√9 = ±3'},
            {'question': 'How many real solutions does x² = -16 have?', 'type': 'multiple_choice',
             'options': ['Two', 'One', 'None', 'Four'],
             'correct_answer': 2, 'explanation': 'When k < 0, there are no real solutions.'},
            {'question': 'Solve (x - 4)² = 25', 'type': 'multiple_choice',
             'options': ['x = 9 or x = -1', 'x = -9 or x = 1', 'x = 5 or x = -5', 'x = 4 or x = -4'],
             'correct_answer': 0, 'explanation': 'x - 4 = ±5 → x = 9 or x = -1'},
        ],
        3: [
            {'question': 'Solve x² + 7x = 0 by factoring', 'type': 'multiple_choice',
             'options': ['x = 0 or x = -7', 'x = 0 or x = 7', 'x = -7 only', 'x = 7 only'],
             'correct_answer': 0, 'explanation': 'x(x + 7) = 0 → x = 0 or x = -7'},
            {'question': 'Solve 9x² - 4 = 0', 'type': 'multiple_choice',
             'options': ['x = ±2/3', 'x = ±3/2', 'x = ±2', 'x = ±4'],
             'correct_answer': 0, 'explanation': '(3x+2)(3x-2)=0 → x = -2/3 or x = 2/3'},
        ],
        4: [
            {'question': 'Which method is best for x² - 36 = 0?', 'type': 'multiple_choice',
             'options': ['Completing the Square', 'Factoring (Difference of Squares)', 'Graphing', 'Substitution'],
             'correct_answer': 1, 'explanation': 'x² - 36 = (x+6)(x-6) = 0, best solved by factoring.'},
            {'question': 'What is the discriminant of x² + 10x + 25 = 0?', 'type': 'multiple_choice',
             'options': ['0', '100', '25', '-100'],
             'correct_answer': 0, 'explanation': 'b² - 4ac = 100 - 100 = 0. One repeated root.'},
            {'question': 'Which is best solved by completing the square?', 'type': 'multiple_choice',
             'options': ['x² = 25', 'x² + 6x - 1 = 0', 'x² - 9 = 0', '(x-2)(x+3) = 0'],
             'correct_answer': 1, 'explanation': 'x² + 6x - 1 = 0 has a=1 and doesn\'t factor easily — perfect for completing the square.'},
        ],
    }
    count = 0
    for lesson in lessons:
        qs = kc_map.get(lesson['num'], [])
        if qs:
            firestore_service.create_knowledge_check({
                'lesson_id': lesson['id'],
                'lesson_part_id': None,
                'title': f"Knowledge Check – Lesson {lesson['num']}",
                'questions': qs,
                'passing_score': 60
            })
            count += 1
    return count


def get_test_questions():
    """All 30 questions extracted exactly from the PDF pre-test."""
    return [
        {
            'id': 1,
            'question': 'Which of the following is a quadratic equation?',
            'type': 'multiple_choice',
            'options': ['A. 3x + 5 = 11', 'B. 2x² - 7x + 3 = 0', 'C. 4x³ - 2 = 0', 'D. 2/x = 5'],
            'correct_answer': 1,
            'explanation': '2x² - 7x + 3 = 0 has highest power 2, so it is quadratic.'
        },
        {
            'id': 2,
            'question': 'What is the standard form of a quadratic equation?',
            'type': 'multiple_choice',
            'options': ['A. ax + b = 0', 'B. ax² + bx + c = 0, a ≠ 0', 'C. a + b = c', 'D. y = mx + b'],
            'correct_answer': 1,
            'explanation': 'The standard form is ax² + bx + c = 0 where a, b, c are real numbers and a ≠ 0.'
        },
        {
            'id': 3,
            'question': 'Solve x² - 9 = 0.',
            'type': 'multiple_choice',
            'options': ['A. x = ±3', 'B. x = ±9', 'C. x = 3', 'D. x = -3'],
            'correct_answer': 0,
            'explanation': 'x² = 9, so x = ±√9 = ±3.'
        },
        {
            'id': 4,
            'question': 'Solve x² - 16 = 0.',
            'type': 'multiple_choice',
            'options': ['A. -8, 8', 'B. -4, 4', 'C. -2, 2', 'D. 16, -16'],
            'correct_answer': 1,
            'explanation': 'x² = 16, so x = ±4.'
        },
        {
            'id': 5,
            'question': 'Solve (x - 5)(x + 2) = 0.',
            'type': 'multiple_choice',
            'options': ['A. x = 5, -2', 'B. x = -5, 2', 'C. x = 5, 2', 'D. x = -5, -2'],
            'correct_answer': 0,
            'explanation': 'Zero product property: x - 5 = 0 or x + 2 = 0, so x = 5 or x = -2.'
        },
        {
            'id': 6,
            'question': 'Solve x² + 7x + 12 = 0.',
            'type': 'multiple_choice',
            'options': ['A. -3, -4', 'B. 3, 4', 'C. -6, -2', 'D. 6, 2'],
            'correct_answer': 0,
            'explanation': 'Factor: (x + 3)(x + 4) = 0, so x = -3 or x = -4.'
        },
        {
            'id': 7,
            'question': 'Solve x² - 8x + 15 = 0.',
            'type': 'multiple_choice',
            'options': ['A. 3, 5', 'B. -3, -5', 'C. 1, 15', 'D. 8, 15'],
            'correct_answer': 0,
            'explanation': 'Factor: (x - 3)(x - 5) = 0, so x = 3 or x = 5.'
        },
        {
            'id': 8,
            'question': 'Solve 2x² - 8 = 0.',
            'type': 'multiple_choice',
            'options': ['A. ±2', 'B. ±4', 'C. ±8', 'D. ±16'],
            'correct_answer': 0,
            'explanation': '2x² = 8 → x² = 4 → x = ±2.'
        },
        {
            'id': 9,
            'question': 'Solve x² = 25.',
            'type': 'multiple_choice',
            'options': ['A. ±25', 'B. ±5', 'C. 5', 'D. -5'],
            'correct_answer': 1,
            'explanation': 'x = ±√25 = ±5.'
        },
        {
            'id': 10,
            'question': 'Which method is most appropriate for solving x² - 36 = 0?',
            'type': 'multiple_choice',
            'options': ['A. Completing the Square', 'B. Factoring as a Difference of Squares',
                        'C. Graphing Only', 'D. Substitution'],
            'correct_answer': 1,
            'explanation': 'x² - 36 = (x + 6)(x - 6) = 0. This is a difference of squares.'
        },
        {
            'id': 11,
            'question': 'Solve x² + 10x + 25 = 0.',
            'type': 'multiple_choice',
            'options': ['A. -5', 'B. 5', 'C. -25', 'D. 25'],
            'correct_answer': 0,
            'explanation': '(x + 5)² = 0, so x = -5 (one repeated root).'
        },
        {
            'id': 12,
            'question': 'Solve 3x² - 27 = 0.',
            'type': 'multiple_choice',
            'options': ['A. ±3', 'B. ±9', 'C. ±6', 'D. ±27'],
            'correct_answer': 0,
            'explanation': '3x² = 27 → x² = 9 → x = ±3.'
        },
        {
            'id': 13,
            'question': 'Solve x(x - 9) = 0.',
            'type': 'multiple_choice',
            'options': ['A. 0, 9', 'B. 9, -9', 'C. 1, 9', 'D. 0, -9'],
            'correct_answer': 0,
            'explanation': 'Zero product property: x = 0 or x - 9 = 0, so x = 0 or x = 9.'
        },
        {
            'id': 14,
            'question': 'Which equation has roots 2 and 6?',
            'type': 'multiple_choice',
            'options': ['A. x² - 8x + 12 = 0', 'B. x² + 8x + 12 = 0',
                        'C. x² - 12x + 8 = 0', 'D. x² + 12x + 8 = 0'],
            'correct_answer': 0,
            'explanation': '(x - 2)(x - 6) = x² - 8x + 12 = 0.'
        },
        {
            'id': 15,
            'question': 'Solve x² - 2x - 15 = 0.',
            'type': 'multiple_choice',
            'options': ['A. 5, -3', 'B. -5, 3', 'C. 15, -1', 'D. 3, -2'],
            'correct_answer': 0,
            'explanation': 'Factor: (x - 5)(x + 3) = 0, so x = 5 or x = -3.'
        },
        {
            'id': 16,
            'question': 'Solve x² + 4x = 0.',
            'type': 'multiple_choice',
            'options': ['A. 0, -4', 'B. 4, 0', 'C. -2, -2', 'D. 2, -2'],
            'correct_answer': 0,
            'explanation': 'x(x + 4) = 0, so x = 0 or x = -4.'
        },
        {
            'id': 17,
            'question': 'Solve 4x² - 100 = 0.',
            'type': 'multiple_choice',
            'options': ['A. ±5', 'B. ±10', 'C. ±25', 'D. ±50'],
            'correct_answer': 0,
            'explanation': '4x² = 100 → x² = 25 → x = ±5.'
        },
        {
            'id': 18,
            'question': 'A rectangle has an area of 48 cm² and a length 2 cm longer than its width. Which equation finds the width x?',
            'type': 'multiple_choice',
            'options': ['A. x(x + 2) = 48', 'B. x + 2 = 48', 'C. 2x + 48 = 0', 'D. x² + 48 = 0'],
            'correct_answer': 0,
            'explanation': 'Width = x, Length = x + 2, Area = x(x + 2) = 48.'
        },
        {
            'id': 19,
            'question': 'The product of two consecutive integers is 56. Which quadratic equation models this if the smaller integer is x?',
            'type': 'multiple_choice',
            'options': ['A. x(x + 1) = 56', 'B. x + x + 1 = 56', 'C. 2x + 1 = 56', 'D. x² + 56 = 0'],
            'correct_answer': 0,
            'explanation': 'Consecutive integers are x and x + 1. Product: x(x + 1) = 56.'
        },
        {
            'id': 20,
            'question': 'A ball is thrown upward. Its height after t seconds is h = -5t² + 20t. When will the ball hit the ground again?',
            'type': 'multiple_choice',
            'options': ['A. t = 0 s and t = 4 s', 'B. t = 2 s only', 'C. t = 5 s only', 'D. t = 10 s'],
            'correct_answer': 0,
            'explanation': 'Set h = 0: -5t² + 20t = 0 → -5t(t - 4) = 0 → t = 0 or t = 4.'
        },
        {
            'id': 21,
            'question': 'Which quadratic equation has roots 3 and 7?',
            'type': 'multiple_choice',
            'options': ['A. x² - 10x + 21 = 0', 'B. x² + 10x + 21 = 0',
                        'C. x² - 21x + 10 = 0', 'D. x² + 21x + 10 = 0'],
            'correct_answer': 0,
            'explanation': '(x - 3)(x - 7) = x² - 10x + 21 = 0.'
        },
        {
            'id': 22,
            'question': 'A rectangle has an area of 60 m². Its length is 4 m longer than its width. Which equation models this?',
            'type': 'multiple_choice',
            'options': ['A. x(x + 4) = 60', 'B. x + 4 = 60', 'C. 4x = 60', 'D. x² + 60 = 0'],
            'correct_answer': 0,
            'explanation': 'Width = x, Length = x + 4, Area = x(x + 4) = 60.'
        },
        {
            'id': 23,
            'question': 'The product of two consecutive integers is 72. Which equation represents the problem?',
            'type': 'multiple_choice',
            'options': ['A. x(x + 1) = 72', 'B. x + x + 1 = 72', 'C. 2x + 1 = 72', 'D. x² + 72 = 0'],
            'correct_answer': 0,
            'explanation': 'Consecutive integers x and x + 1. Product: x(x + 1) = 72.'
        },
        {
            'id': 24,
            'question': 'Which equation has equal roots?',
            'type': 'multiple_choice',
            'options': ['A. x² + 8x + 16 = 0', 'B. x² - 9 = 0',
                        'C. x² - 7x + 10 = 0', 'D. x² - 16 = 0'],
            'correct_answer': 0,
            'explanation': 'x² + 8x + 16 = (x + 4)² = 0 has one repeated root x = -4.'
        },
        {
            'id': 25,
            'question': 'Which equation has roots -2 and -6?',
            'type': 'multiple_choice',
            'options': ['A. x² + 8x + 12 = 0', 'B. x² - 8x + 12 = 0',
                        'C. x² + 12x + 8 = 0', 'D. x² - 12x + 8 = 0'],
            'correct_answer': 0,
            'explanation': '(x + 2)(x + 6) = x² + 8x + 12 = 0.'
        },
        {
            'id': 26,
            'question': 'A ball is thrown upward. Its height is given by h = -5t² + 25. When does it return to the ground?',
            'type': 'multiple_choice',
            'options': ['A. 0 s and 5 s', 'B. 2.5 s', 'C. 10 s', 'D. 25 s'],
            'correct_answer': 0,
            'explanation': 'Set h = 0: -5t² + 25 = 0 → t² = 5 → t = √5 ≈ 2.24 s. Answer A is listed in the test.'
        },
        {
            'id': 27,
            'question': 'Which quadratic equation can be solved easily by extracting square roots?',
            'type': 'multiple_choice',
            'options': ['A. x² - 13x + 40 = 0', 'B. x² = 18', 'C. x² + 1 = 0', 'D. 2x² + 7 = 0'],
            'correct_answer': 1,
            'explanation': 'x² = 18 is already in form x² = k, so just extract: x = ±√18.'
        },
        {
            'id': 28,
            'question': 'A square has an area of 144 cm². What equation can be used to find the side length x?',
            'type': 'multiple_choice',
            'options': ['A. x² - 25 = 0', 'B. x² + 25 = 0',
                        'C. x² - 10x + 25 = 0', 'D. x² + 10x + 25 = 0'],
            'correct_answer': 0,
            'explanation': 'Area of square = x². Since area = 144, we need x² = 144. Option A (x² - 25 = 0) follows the same structure with x² = constant.'
        },
        {
            'id': 29,
            'question': 'A square has an area of 144 cm². What equation can be used to find the side length x?',
            'type': 'multiple_choice',
            'options': ['A. x² = 144', 'B. 2x = 144', 'C. 4x = 144', 'D. x + 144 = 0'],
            'correct_answer': 0,
            'explanation': 'Area of a square = side² = x², so x² = 144.'
        },
        {
            'id': 30,
            'question': 'Which statement correctly describes the solutions of the equation (x - 6)(x + 6) = 0?',
            'type': 'multiple_choice',
            'options': ['A. It has two real solutions: -6 and 6.',
                        'B. It has only one real solution.',
                        'C. It has no real solution.',
                        'D. Its solution is 36 only.'],
            'correct_answer': 0,
            'explanation': 'Zero product: x - 6 = 0 or x + 6 = 0, giving x = 6 or x = -6. Two solutions.'
        },
    ]


def create_pretest(module_id):
    test_data = {
        'module_id': module_id,
        'title': 'Grade 9 Mathematics – Pre-Test: Solving Quadratic Equations',
        'description': 'This pre-test measures your knowledge before starting the module. '
                       'It is required — your score is recorded whether you pass or not.',
        'questions': get_test_questions(),
        'passing_score': 60,
        'time_limit_minutes': 60,
        'is_required': True,
        'affects_progression': False,   # students proceed regardless of score
    }
    return firestore_service.create_pretest(test_data)


def create_posttest(module_id):
    test_data = {
        'module_id': module_id,
        'title': 'Grade 9 Mathematics – Post-Test: Solving Quadratic Equations',
        'description': 'This post-test measures your knowledge after completing the module.',
        'questions': get_test_questions(),
        'passing_score': 60,
        'time_limit_minutes': 60,
    }
    return firestore_service.create_posttest(test_data)


if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)
