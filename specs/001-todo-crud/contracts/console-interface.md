# Console Interface Contract: Todo CRUD (Phase I)

**Feature**: Todo CRUD Operations
**Date**: 2025-12-29
**Phase**: 1 - Design & Contracts

## Overview

This document specifies the console interface contract for the Todo CRUD application, defining menu structure, input/output formats, and user interaction flows.

## Interface Components

### Main Menu

**Display Format**:
```
=== Todo App ===
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Exit

Enter choice (1-6):
```

**Input**: Single integer (1-6)

**Behavior**:
- Valid choice (1-6): Execute corresponding operation
- Invalid choice: Display "Invalid choice. Please enter 1-6." and redisplay menu
- Non-numeric input: Display "Invalid input. Please enter a number." and redisplay menu

**Exit Condition**: Choice 6 exits application with message "Goodbye!"

---

## Operation Contracts

### 1. Add Task

**User Flow**:
```
Enter choice (1-6): 1

Enter task title: Buy groceries
Enter task description (optional): Get milk, eggs, and bread

✓ Task created with ID 1
```

**Inputs**:
- `title` (string, required): Task title
- `description` (string, optional): Task details (can be empty)

**Output - Success**:
```
✓ Task created with ID {id}
```

**Output - Error (Empty Title)**:
```
✗ Error: Title cannot be empty
```

**Validation**:
- Title MUST NOT be empty or whitespace-only
- Description MAY be empty (press Enter without typing)

**Acceptance Criteria Mapping**:
- User Story 1, Scenario 1: Title "Write report", Description "Complete quarterly report"
- User Story 1, Scenario 2: Title "Call dentist", Description "Schedule appointment"

---

### 2. View All Tasks

**User Flow (With Tasks)**:
```
Enter choice (1-6): 2

=== All Tasks ===
ID: 1
Title: Buy groceries
Description: Get milk, eggs, and bread
Status: Incomplete

ID: 2
Title: Write report
Description: Complete quarterly report
Status: Complete

---
Total: 2 tasks
```

**User Flow (No Tasks)**:
```
Enter choice (1-6): 2

No tasks available. Add a task to get started!
```

**Inputs**: None

**Output Format - Per Task**:
```
ID: {id}
Title: {title}
Description: {description}
Status: {Completed/Incomplete}
```

**Output Format - Summary**:
```
---
Total: {count} task(s)
```

**Behavior**:
- Display all tasks in order of creation (list order)
- Show completed status as "Complete" or "Incomplete"
- Empty description shown as blank line (not "None" or "N/A")
- If no tasks exist, show friendly message per edge case handling

**Acceptance Criteria Mapping**:
- User Story 2, Scenario 1: Display all three tasks with ID, title, status
- User Story 2, Scenario 2: No tasks message
- User Story 2, Scenario 3: Mixed completion states visible

---

### 3. Update Task

**User Flow**:
```
Enter choice (1-6): 3

Enter task ID to update: 1
Enter new title (leave blank to keep current): Buy groceries and snacks
Enter new description (leave blank to keep current): Get milk, eggs, bread, and chips

✓ Task 1 updated successfully
```

**Inputs**:
- `task_id` (integer, required): ID of task to update
- `new_title` (string, optional): New title or blank to keep current
- `new_description` (string, optional): New description or blank to keep current

**Output - Success**:
```
✓ Task {id} updated successfully
```

**Output - Error (Invalid ID)**:
```
✗ Error: Task ID {id} not found
```

**Output - Error (Empty Title When Provided)**:
```
✗ Error: Title cannot be empty. Task not updated.
```

**Validation**:
- Task ID MUST exist
- If new title provided (not blank), it MUST NOT be empty/whitespace
- Blank inputs preserve existing values
- Both fields can be blank (no changes made, but not an error)

**Behavior**:
- Blank input = keep current value
- Non-blank input = replace with new value
- Updating completed task is allowed (no restriction)

**Acceptance Criteria Mapping**:
- User Story 4, Scenario 1: Update title only
- User Story 4, Scenario 2: Update description only
- User Story 4, Scenario 3: Invalid ID error
- User Story 4, Scenario 4: Update both fields

---

### 4. Delete Task

**User Flow**:
```
Enter choice (1-6): 4

Enter task ID to delete: 3

✓ Task 3 deleted successfully
```

**Inputs**:
- `task_id` (integer, required): ID of task to delete

**Output - Success**:
```
✓ Task {id} deleted successfully
```

**Output - Error (Invalid ID)**:
```
✗ Error: Task ID {id} not found
```

**Validation**:
- Task ID MUST exist

**Behavior**:
- Permanently removes task from memory
- No confirmation prompt (Phase I simplicity)
- Deleted IDs are never reused

**Acceptance Criteria Mapping**:
- User Story 5, Scenario 1: Delete existing task
- User Story 5, Scenario 2: Invalid ID error
- User Story 5, Scenario 3: Delete middle task, others remain

---

### 5. Mark Task Complete

**User Flow**:
```
Enter choice (1-6): 5

Enter task ID to mark complete: 1

✓ Task 1 marked as complete
```

**Inputs**:
- `task_id` (integer, required): ID of task to mark complete

**Output - Success**:
```
✓ Task {id} marked as complete
```

**Output - Error (Invalid ID)**:
```
✗ Error: Task ID {id} not found
```

**Validation**:
- Task ID MUST exist

**Behavior**:
- Sets completed status to True
- Marking already-complete task is allowed (idempotent, no error)
- No "uncomplete" operation (Phase I scope)

**Acceptance Criteria Mapping**:
- User Story 3, Scenario 1: Mark incomplete task complete
- User Story 3, Scenario 2: Invalid ID error
- User Story 3, Scenario 3: Mark already-complete task (no error)

---

### 6. Exit

**User Flow**:
```
Enter choice (1-6): 6

Goodbye!
```

**Inputs**: None

**Output**:
```
Goodbye!
```

**Behavior**:
- Displays farewell message
- Terminates program
- All data lost (in-memory constraint)

---

## Error Handling Contract

### Error Message Format

**Pattern**: `✗ Error: {specific_error_message}`

**Examples**:
- `✗ Error: Title cannot be empty`
- `✗ Error: Task ID 999 not found`
- `✗ Error: Invalid choice. Please enter 1-6.`

**Requirements** (FR-009, FR-013, FR-014):
- All errors display message and return to main menu (no crash)
- Invalid ID errors include the attempted ID number
- Messages suggest corrective action when applicable

### Input Validation Errors

| Invalid Input | Error Message | Recovery |
|---------------|---------------|----------|
| Empty title | "Title cannot be empty" | Re-prompt or return to menu |
| Non-existent ID | "Task ID {id} not found" | Return to menu |
| Non-numeric menu choice | "Invalid input. Please enter a number." | Re-prompt menu |
| Out-of-range choice | "Invalid choice. Please enter 1-6." | Re-prompt menu |

---

## User Experience Flow

### First-Time User Journey (SC-006)

```
[App starts]
=== Todo App ===
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Exit

Enter choice (1-6): 1

Enter task title: My first task
Enter task description (optional): Testing the app

✓ Task created with ID 1

[Menu redisplays]

Enter choice (1-6): 2

=== All Tasks ===
ID: 1
Title: My first task
Description: Testing the app
Status: Incomplete

---
Total: 1 task(s)

[Menu redisplays]
```

**Observations**:
- Clear numbered menu guides user (no documentation needed)
- Prompts explain what to enter
- Immediate feedback after each action
- Optional inputs indicated with "(optional)"

---

## Input/Output Standards

### Input Prompts

**Format**: `{Action}: `
- "Enter choice (1-6): "
- "Enter task title: "
- "Enter task ID to update: "

**Style**:
- Concise, action-oriented
- End with colon and space
- Indicate optional inputs explicitly

### Success Messages

**Format**: `✓ {action} {result}`
- Use checkmark symbol (✓) for visual success indication
- Active voice ("Task created", not "Task has been created")
- Include relevant ID for reference

### Error Messages

**Format**: `✗ Error: {explanation}`
- Use cross symbol (✗) for visual error indication
- Start with "Error:" for clarity
- Include specific details (IDs, what went wrong)

### Separation

- Blank line after each operation before redisplaying menu
- Section headers surrounded by blank lines
- Clear visual hierarchy with headers and delimiters

---

## Edge Case Handling

### No Tasks Exist (Edge Case 4)
```
Enter choice (1-6): 2

No tasks available. Add a task to get started!
```
**Implementation**: Check if task list is empty, display friendly message

### Invalid ID Operations (Edge Case 3)
```
Enter choice (1-6): 5
Enter task ID to mark complete: 999

✗ Error: Task ID 999 not found
```
**Implementation**: Linear search for ID, return error tuple if not found

### Empty Title Input (Edge Case 1)
```
Enter task title:
✗ Error: Title cannot be empty
```
**Implementation**: Strip whitespace, check if result is empty string

### Large ID Numbers (Edge Case 5)
```
ID: 1523
Title: Task number 1523
...
```
**Implementation**: No special handling needed, Python integers scale

---

## Compliance Mapping

| Functional Requirement | Interface Contract Element |
|------------------------|---------------------------|
| FR-005: View all tasks showing id, title, status | View All Tasks display format |
| FR-009: Clear error messages for non-existent IDs | Error message format with ID |
| FR-012: Console/terminal text interface | All operations via stdin/stdout |
| FR-013: Graceful error handling without crashes | Error tuple pattern, return to menu |
| FR-014: Error messages include invalid ID | "Task ID {id} not found" pattern |
| SC-002: Clear feedback for every operation | Success messages for all operations |
| SC-006: First task creation without documentation | Self-documenting menu and prompts |

---

## Implementation Notes

### Main Loop Structure

```
while True:
    display_menu()
    choice = get_user_choice()

    if choice == 1:
        add_task()
    elif choice == 2:
        view_tasks()
    elif choice == 3:
        update_task()
    elif choice == 4:
        delete_task()
    elif choice == 5:
        mark_complete()
    elif choice == 6:
        print("Goodbye!")
        break
    else:
        print("✗ Error: Invalid choice. Please enter 1-6.")
```

### Operation Pattern

```
def add_task():
    title = input("Enter task title: ")
    description = input("Enter task description (optional): ")

    success, message = todo_manager.add_task(title, description)
    print(message)
```

**Rationale**: Consistent pattern across all operations separates UI (main.py) from business logic (todo_manager.py).

---

## Next Steps

Proceed to generate `quickstart.md` with usage examples demonstrating the complete user experience.
