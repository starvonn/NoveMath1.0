# Correct Lesson Structure - Based on Your Feedback

## What You Want:

### LESSON 1: Introduction to Quadratic Equations

**Part 1: What is a Quadratic Equation?**
1. Show Part 1 content only
2. Button: [Take Knowledge Check]
3. Complete KC → **Unlock Part 2**

**Part 2: Identifying Quadratic Equations**
1. Show Part 2 content (unlocked after Part 1 KC passed)
2. Button: [Take Knowledge Check]
3. Complete KC → **Unlock Next Lesson** (since this is last part)

---

### LESSON 2: Solving by Extracting Square Roots

**Part 1: Finding Square Roots**
1. Show Part 1 content
2. Button: [Take Knowledge Check]
3. Complete KC → **Unlock Part 2**

**Part 2: Properties of x² = k**
1. Show Part 2 content
2. Button: [Take Knowledge Check]
3. Complete KC → **Unlock Part 3**

**Part 3: Solving by Extraction**
1. Show Part 3 content
2. Button: [Take Knowledge Check]
3. Complete KC → **Unlock Next Lesson**

---

## Implementation Changes Needed:

### 1. Lesson View Route (`lessons/routes.py`)
```python
# Get current part being worked on
current_part_index = get_user_current_part(user_id, lesson_id)
current_part = lesson_parts[current_part_index] if current_part_index < len(lesson_parts) else None

# Get KC for current part only
knowledge_check = get_kc_for_part(current_part.id)

# Show next lesson button ONLY if all parts completed
all_parts_completed = check_all_parts_completed(user_id, lesson_id)
```

### 2. Template Changes
- Show ONLY current part content (not all parts)
- Show KC button for current part only
- After KC completion, show message: "Part completed! Click to continue →"
- Show "Next Lesson" button ONLY when all parts done

### 3. Database Structure
Currently:
- `knowledge_checks` → linked to `lesson_id`

Should be:
- `knowledge_checks` → linked to `lesson_part_id`

### 4. User Progress Tracking
Need to track:
- Which parts user has completed (per lesson)
- Which part they're currently on
- When all parts done → unlock next lesson

---

## Quick Decision:

Do you want me to:

**Option A:** Restructure EVERYTHING properly (takes time, but perfect)
- Update database structure
- Link KCs to parts (not lessons)
- Add proper progression tracking
- Show one part at a time
- Full part-by-part unlocking

**Option B:** Quick fix (keeps current structure)
- Keep showing all parts at once
- Just hide "Next Lesson" until all KCs passed
- Simpler but not ideal

Which do you prefer?
