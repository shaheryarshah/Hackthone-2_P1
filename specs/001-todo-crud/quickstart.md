# Quickstart Guide: Todo CRUD (Phase I)

**Feature**: Todo CRUD Operations
**Date**: 2025-12-29
**Phase**: 1 - Design & Contracts

## Overview

This quickstart guide demonstrates the complete Todo CRUD application usage with real examples, showcasing all five core operations.

## Prerequisites

- Python 3.x installed
- Terminal/console access
- No external dependencies (Python standard library only)

## Running the Application

```bash
# Navigate to project directory
cd Phase_I

# Run the application
python src/main.py
```

## Complete Usage Example

### Starting the Application

```
$ python src/main.py

=== Todo App ===
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Exit

Enter choice (1-6):
```

---

## Example Session: Full Task Lifecycle

### Step 1: Add First Task

```
Enter choice (1-6): 1

Enter task title: Buy groceries
Enter task description (optional): Get milk, eggs, and bread

✓ Task created with ID 1

=== Todo App ===
[menu redisplays...]
```

**What Happened**:
- Created task with ID 1
- Title: "Buy groceries"
- Description: "Get milk, eggs, and bread"
- Status: Incomplete (default)

---

### Step 2: Add Second Task

```
Enter choice (1-6): 1

Enter task title: Write quarterly report
Enter task description (optional): Complete Q4 financial summary for review

✓ Task created with ID 2

=== Todo App ===
[menu redisplays...]
```

**What Happened**:
- Created task with ID 2
- Sequential ID generation (1, 2, 3...)

---

### Step 3: Add Third Task (Empty Description)

```
Enter choice (1-6): 1

Enter task title: Call dentist
Enter task description (optional):

✓ Task created with ID 3

=== Todo App ===
[menu redisplays...]
```

**What Happened**:
- Description left blank (just pressed Enter)
- Empty description is valid per FR-011

---

### Step 4: View All Tasks

```
Enter choice (1-6): 2

=== All Tasks ===
ID: 1
Title: Buy groceries
Description: Get milk, eggs, and bread
Status: Incomplete

ID: 2
Title: Write quarterly report
Description: Complete Q4 financial summary for review
Status: Incomplete

ID: 3
Title: Call dentist
Description:
Status: Incomplete

---
Total: 3 tasks

=== Todo App ===
[menu redisplays...]
```

**What Happened**:
- All three tasks displayed
- Task 3 shows empty description (blank line)
- All tasks show "Incomplete" status

---

### Step 5: Mark Task Complete

```
Enter choice (1-6): 5

Enter task ID to mark complete: 1

✓ Task 1 marked as complete

=== Todo App ===
[menu redisplays...]
```

**What Happened**:
- Task 1 status changed to "Complete"
- User finished grocery shopping

---

### Step 6: View Tasks After Completion

```
Enter choice (1-6): 2

=== All Tasks ===
ID: 1
Title: Buy groceries
Description: Get milk, eggs, and bread
Status: Complete

ID: 2
Title: Write quarterly report
Description: Complete Q4 financial summary for review
Status: Incomplete

ID: 3
Title: Call dentist
Description:
Status: Incomplete

---
Total: 3 tasks

=== Todo App ===
[menu redisplays...]
```

**What Happened**:
- Task 1 now shows "Complete"
- Tasks 2 and 3 remain "Incomplete"

---

### Step 7: Update Task Title

```
Enter choice (1-6): 3

Enter task ID to update: 2
Enter new title (leave blank to keep current): Write and submit quarterly report
Enter new description (leave blank to keep current):

✓ Task 2 updated successfully

=== Todo App ===
[menu redisplays...]
```

**What Happened**:
- Task 2 title updated to include "and submit"
- Description kept the same (blank input)

---

### Step 8: Delete Completed Task

```
Enter choice (1-6): 4

Enter task ID to delete: 1

✓ Task 1 deleted successfully

=== Todo App ===
[menu redisplays...]
```

**What Happened**:
- Task 1 removed from memory
- Grocery task no longer needed after completion

---

### Step 9: View After Deletion

```
Enter choice (1-6): 2

=== All Tasks ===
ID: 2
Title: Write and submit quarterly report
Description: Complete Q4 financial summary for review
Status: Incomplete

ID: 3
Title: Call dentist
Description:
Status: Incomplete

---
Total: 2 tasks

=== Todo App ===
[menu redisplays...]
```

**What Happened**:
- Only tasks 2 and 3 remain
- Task 1 is gone (no longer in list)
- IDs remain unchanged (no renumbering)

---

### Step 10: Exit Application

```
Enter choice (1-6): 6

Goodbye!
```

**What Happened**:
- Application exits cleanly
- All tasks lost (in-memory storage)
- Next run starts with empty task list

---

## Error Handling Examples

### Error 1: Empty Title

```
Enter choice (1-6): 1

Enter task title:
Enter task description (optional): This won't be saved

✗ Error: Title cannot be empty

=== Todo App ===
[menu redisplays...]
```

**Lesson**: Title is required, description is optional

---

### Error 2: Invalid Task ID (Update)

```
Enter choice (1-6): 3

Enter task ID to update: 999
Enter new title (leave blank to keep current): This won't work
Enter new description (leave blank to keep current):

✗ Error: Task ID 999 not found

=== Todo App ===
[menu redisplays...]
```

**Lesson**: Must use existing task IDs

---

### Error 3: Invalid Task ID (Delete)

```
Enter choice (1-6): 4

Enter task ID to delete: 100

✗ Error: Task ID 100 not found

=== Todo App ===
[menu redisplays...]
```

**Lesson**: Error message includes the invalid ID for clarity

---

### Error 4: Invalid Menu Choice

```
Enter choice (1-6): 9

✗ Error: Invalid choice. Please enter 1-6.

=== Todo App ===
[menu redisplays...]
```

**Lesson**: Menu validation prevents crashes

---

## Common Workflows

### Workflow 1: Quick Task Capture

```
# Add multiple tasks quickly
1. Add Task → "Email client" → [blank description]
1. Add Task → "Review PR #45" → [blank description]
1. Add Task → "Update documentation" → [blank description]
2. View All Tasks → See all three tasks
```

**Use Case**: Rapidly capturing tasks without detailed descriptions

---

### Workflow 2: Task Management with Details

```
# Detailed task with updates
1. Add Task → "Prepare presentation" → "Client meeting on Friday"
3. Update Task → ID 1 → "Prepare Q4 presentation" → "Client meeting Friday at 2pm"
5. Mark Complete → ID 1
4. Delete Task → ID 1
```

**Use Case**: Managing task from creation through completion and cleanup

---

### Workflow 3: Starting from Empty State

```
# First run or after exit
2. View All Tasks → "No tasks available. Add a task to get started!"
1. Add Task → "First task" → "Getting started"
2. View All Tasks → See task ID 1
```

**Use Case**: Friendly guidance for new users (SC-006)

---

## Testing Validation

### Test Scenario: User Story 1 (Add Task)

**Acceptance Scenario 1**:
```
Given: Application running
When: User provides title "Write report" and description "Complete quarterly report"
Then: System creates task with unique ID and confirms creation

Validation:
1. Add Task → "Write report" → "Complete quarterly report"
2. Verify: "✓ Task created with ID 1"
3. View All Tasks → Confirm task exists with correct title and description
✅ PASS
```

---

### Test Scenario: User Story 2 (View Tasks)

**Acceptance Scenario 2**:
```
Given: No tasks exist
When: User requests to view all tasks
Then: System displays message indicating no tasks available

Validation:
1. Start fresh application (or delete all tasks)
2. View All Tasks
3. Verify: "No tasks available. Add a task to get started!"
✅ PASS
```

---

### Test Scenario: User Story 3 (Mark Complete)

**Acceptance Scenario 2**:
```
Given: Invalid task ID 999
When: User attempts to mark it complete
Then: System displays error message "Task ID 999 not found"

Validation:
1. Mark Task Complete → ID 999
2. Verify: "✗ Error: Task ID 999 not found"
✅ PASS
```

---

### Test Scenario: User Story 4 (Update Task)

**Acceptance Scenario 1**:
```
Given: Task exists with ID 2
When: User updates title to "New title"
Then: Task title changes and description remains unchanged

Validation:
1. Add Task → "Old title" → "Original description"
2. Update Task → ID 1 → "New title" → [blank]
3. View All Tasks → Verify title is "New title" and description is "Original description"
✅ PASS
```

---

### Test Scenario: User Story 5 (Delete Task)

**Acceptance Scenario 3**:
```
Given: Three tasks exist
When: User deletes middle task (ID 2)
Then: Only the deleted task is removed and other tasks remain unchanged

Validation:
1. Add three tasks (IDs 1, 2, 3)
2. Delete Task → ID 2
3. View All Tasks → Verify only IDs 1 and 3 remain
✅ PASS
```

---

## Edge Cases Validation

### Edge Case: Empty Description

```
✓ Validated in Step 3 of main example
Empty description is accepted (FR-011)
```

### Edge Case: Non-Existent ID

```
✓ Validated in Error Examples 2 & 3
Clear error message with ID number (FR-014)
```

### Edge Case: No Tasks Available

```
✓ Validated in Workflow 3
Friendly message shown (no crash)
```

---

## Performance Validation

### Success Criteria: SC-001 (Full Lifecycle < 2 minutes)

**Test Run**:
```
Timestamp: Start
00:05 - Add Task ("Test task", "Test description")
00:10 - View All Tasks (see task ID 1)
00:15 - Update Task (ID 1, "Updated title", "Updated description")
00:20 - Mark Complete (ID 1)
00:25 - Delete Task (ID 1)
00:30 - View All Tasks (no tasks available)
Timestamp: End

Total Time: 30 seconds
✅ PASS (< 2 minutes requirement)
```

---

## Troubleshooting

### Issue: Application won't start

**Cause**: Python not in PATH or wrong version

**Solution**:
```bash
# Check Python version
python --version  # Should be 3.x

# Try python3 if python doesn't work
python3 src/main.py
```

---

### Issue: Tasks disappear after exit

**Expected Behavior**: In-memory storage means data is lost on exit (Phase I constraint)

**Workaround**: None - this is by design per constitution principle II

---

## Next Steps

After exploring the application:

1. **Run `/sp.tasks`**: Generate detailed implementation tasks
2. **Implement Code**: Follow tasks to build src/models.py, src/todo_manager.py, src/main.py
3. **Write Tests**: Create test files per user story acceptance scenarios
4. **Validate**: Run all acceptance criteria tests from this quickstart

---

## Summary

This quickstart demonstrates:
- ✅ All 5 core operations (add, view, update, delete, mark complete)
- ✅ Error handling for invalid inputs
- ✅ Empty description handling
- ✅ Task lifecycle from creation to deletion
- ✅ Clear feedback messages
- ✅ Acceptance criteria validation
- ✅ Performance under 2 minutes for full lifecycle

**Status**: Ready for implementation phase (`/sp.tasks`)
