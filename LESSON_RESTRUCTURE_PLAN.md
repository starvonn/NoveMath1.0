# Lesson Structure Restructure Plan

## Current Problem

**What the lesson page shows:**
- Generic introduction text
- "Take Knowledge Check" button
- That's it!

**What it SHOULD show (based on your PDF):**
```
LESSON PAGE
├── Learning Objectives (at the top)
├── Part 1 Content (expandable/scrollable)
├── Part 2 Content  
├── Part 3 Content
├── Knowledge Check Button (after reading all parts)
└── Next Lesson Button (after completing KC)
```

## Proper Flow (Like Your PDF)

### Lesson 1: Introduction to Quadratic Equations

**Learning Objectives:**
- Understand what quadratic equations are
- Learn standard form ax² + bx + c = 0
- Identify coefficients a, b, c
- Convert equations to standard form

**Part 1: What is a Quadratic Equation?**
- Content from PDF page 1
- Definition
- Standard form
- Examples

**Part 2: Standard Form and Examples**
- Content from PDF
- Example 1: 2x² + 5x – 3 = 0
- Example 2: Converting 3x(x – 2) = 10

**Knowledge Check** (3-5 questions)
- Question 1: What is a quadratic equation?
- Question 2: Identify a, b, c
- Question 3: Convert to standard form
- etc.

**After KC → Button: "Next Lesson →"**

---

## Solution Options

### Option A: Single Page with Sections (Recommended)
**Structure:**
```html
<div class="lesson-page">
    <section class="objectives">
        <h2>Learning Objectives</h2>
        <ul>
            <li>Objective 1</li>
            <li>Objective 2</li>
        </ul>
    </section>
    
    <section class="lesson-content">
        <div class="part">
            <h3>Part 1: Title</h3>
            <div class="content">
                <!-- Actual content from DB -->
            </div>
        </div>
        
        <div class="part">
            <h3>Part 2: Title</h3>
            <div class="content">
                <!-- Actual content from DB -->
            </div>
        </div>
    </section>
    
    <section class="quiz-section">
        <button>Take Knowledge Check</button>
    </section>
    
    <section class="navigation">
        <button>← Previous Lesson</button>
        <button>Next Lesson →</button>
    </section>
</div>
```

**Pros:**
- Simple, like reading a textbook
- All content visible at once
- Easy to implement
- Students can scroll and review

**Cons:**
- No tracking of which part they're on
- Can't enforce "read before quiz" (but that's okay)

### Option B: Multi-Step with Tabs
Parts shown as tabs, click to switch between them.

**Pros:**
- Cleaner UI
- Can track which parts visited

**Cons:**
- More complex
- Students might miss content

---

## Implementation Plan (Option A - Recommended)

### Step 1: Update lessons/routes.py
```python
@lessons_bp.route('/<lesson_id>')
@login_required
def view_lesson(lesson_id):
    lesson = firestore_service.get_lesson(lesson_id)
    lesson_parts = firestore_service.get_lesson_parts(lesson_id)  # Get all parts
    knowledge_check = get_kc_for_lesson(lesson_id)
    next_lesson = get_next_lesson(lesson.module_id, lesson.order)
    
    return render_template('lessons/view.html',
                         lesson=lesson,
                         lesson_parts=lesson_parts,  # Pass all parts
                         knowledge_check=knowledge_check,
                         next_lesson=next_lesson)
```

### Step 2: Update lessons/view.html Template
```html
<!-- Learning Objectives -->
<section class="objectives-section">
    <h2><i class="bi bi-target"></i> Learning Objectives</h2>
    <ul>
        <li>Understand quadratic equations</li>
        <li>Learn standard form</li>
        <!-- From DB or hardcoded -->
    </ul>
</section>

<!-- Lesson Content - All Parts -->
<section class="lesson-content-section">
    {% for part in lesson_parts %}
    <div class="lesson-part" id="part-{{ loop.index }}">
        <h3>Part {{ loop.index }}: {{ part.title }}</h3>
        <div class="part-content">
            {{ part.content|safe }}
            <!-- This displays the ACTUAL content from Firestore -->
        </div>
    </div>
    {% endfor %}
</section>

<!-- Knowledge Check -->
<section class="kc-section">
    {% if knowledge_check %}
        <a href="/quizzes/knowledge-check/{{ knowledge_check.id }}" class="btn-kc">
            Take Knowledge Check →
        </a>
    {% endif %}
</section>

<!-- Next Lesson Button -->
<section class="navigation">
    {% if next_lesson %}
        <a href="/lessons/{{ next_lesson.id }}" class="btn-next">
            Next Lesson: {{ next_lesson.title }} →
        </a>
    {% endif %}
</section>
```

### Step 3: Add Learning Objectives to Lesson Data
Either:
1. Add `objectives` field to lessons in Firestore
2. Or hardcode based on lesson title
3. Or extract from first part content

---

## Quick Fix NOW

I'll update the template to:
1. Show ALL lesson parts content (not generic text)
2. Add proper navigation buttons
3. Show next lesson button

Then later we can:
- Add learning objectives
- Rebuild full module from PDF
- Add lesson quizzes

Sound good?
