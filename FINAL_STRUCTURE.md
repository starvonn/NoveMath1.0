# Final Lesson Structure - Scrollable with Unlocking

## What You Actually Want:

### Single Page Layout (Scroll to View All)

```
┌─────────────────────────────────────┐
│  Learning Objectives                │
├─────────────────────────────────────┤
│                                     │
│  📖 Part 1: What is a Quadratic?    │
│  - Content here                     │
│  - Examples                         │
│                                     │
│  [Take Knowledge Check] ← Button    │
│                                     │
├─────────────────────────────────────┤
│  🔒 Part 2: Identifying (LOCKED)    │  ← Grayed out, blurred
│  [Content hidden/blurred]           │
│  ❌ Cannot read until Part 1 KC     │
└─────────────────────────────────────┘

AFTER passing Part 1 KC and returning:

┌─────────────────────────────────────┐
│  Learning Objectives                │
├─────────────────────────────────────┤
│                                     │
│  ✅ Part 1: What is a Quadratic?    │
│  - Content (completed)              │
│  ✓ Knowledge Check Passed           │
│                                     │
├─────────────────────────────────────┤
│  ✨ Part 2: Identifying ✨          │  ← ANIMATED UNLOCK!
│  - Content now visible              │
│  - Examples readable                │
│                                     │
│  [Take Knowledge Check] ← New button│
│                                     │
├─────────────────────────────────────┤
│                                     │
│  [Next Lesson: Solving...] ← Only   │
│  shows after Part 2 KC passed       │
└─────────────────────────────────────┘
```

## Features Needed:

### 1. Visual States
- **Locked Part**: Grayed out, blurred text, lock icon overlay
- **Current Part**: Normal, readable, colored borders
- **Completed Part**: Green checkmark, slightly faded
- **Unlocking Animation**: Fade in, slide down, glow effect

### 2. Hover Effects
- Locked part: Shows "Complete Part 1 first" tooltip
- Current part: Highlight border glow
- Completed part: Subtle scale on hover

### 3. Knowledge Checks
- Each part ends with its own KC
- KC button only shows for unlocked parts
- After passing KC, part marked as complete
- Next part unlocks automatically

### 4. Progress Tracking
Need to track per user:
- Which parts are completed
- Which KCs are passed
- Current active part

## Implementation Plan:

### Database Structure Needed:
```
knowledge_checks collection:
- linked to lesson_part_id (not lesson_id)
- one KC per part

user_progress collection:
- completed_parts: ['part_id_1', 'part_id_2']
- current_part: 'part_id_2'
```

### CSS Animations:
```css
.part-locked {
  opacity: 0.3;
  filter: blur(3px);
  pointer-events: none;
}

.part-unlocking {
  animation: unlock 1s ease-in-out;
}

@keyframes unlock {
  0% { opacity: 0; transform: translateY(20px); }
  50% { opacity: 0.5; }
  100% { opacity: 1; transform: translateY(0); }
}
```

### JavaScript:
- Detect when KC is completed
- Trigger unlock animation
- Scroll to newly unlocked part
- Update sidebar status

Ready to implement this?
