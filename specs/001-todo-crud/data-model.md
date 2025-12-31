# Data Model: Todo CRUD (Phase I)

**Feature**: Todo CRUD Operations
**Date**: 2025-12-29
**Phase**: 1 - Design & Contracts

## Overview

This document specifies the data model for the Todo CRUD application, defining entities, attributes, validation rules, and state transitions.

## Entities

### Todo

Represents a single task item that users can create, view, update, complete, and delete.

**Attributes**:

| Attribute | Type | Required | Default | Validation | Description |
|-----------|------|----------|---------|------------|-------------|
| `id` | integer | Yes | Auto-generated | Must be unique, sequential, >= 1 | Unique identifier assigned on creation (FR-002) |
| `title` | string | Yes | None | Cannot be empty | Brief description of the task (FR-010) |
| `description` | string | No | Empty string | No constraints | Detailed information about the task (FR-011) |
| `completed` | boolean | Yes | `False` | True or False only | Indicates if task is finished (FR-003) |

**Validation Rules**:

1. **ID Generation** (FR-002):
   - IDs are sequential integers starting from 1
   - Generated automatically on task creation
   - Never reused, even after deletion
   - Managed by TodoManager, not Todo class

2. **Title Validation** (FR-010):
   - MUST NOT be empty string
   - MUST NOT be only whitespace
   - Length: unlimited (Phase I has no constraints)
   - Error message: "Title cannot be empty"

3. **Description Validation** (FR-011):
   - MAY be empty string
   - No validation required
   - Length: unlimited

4. **Completed Status** (FR-003):
   - Default value: `False` on creation
   - Can be toggled via mark_complete operation
   - No validation needed (boolean type enforces constraint)

---

## State Transitions

### Todo Lifecycle

```
┌─────────┐
│ Created │ (id assigned, completed=False)
└────┬────┘
     │
     ▼
┌────────────┐
│ Incomplete │ ◄─────────┐
└────┬───────┘           │
     │                   │
     │ mark_complete     │ update (optional)
     │                   │
     ▼                   │
┌──────────┐             │
│ Complete │ ────────────┘
└────┬─────┘
     │
     │ (complete tasks can still be updated/deleted)
     │
     ▼
┌─────────┐
│ Deleted │ (removed from memory)
└─────────┘
```

**State Descriptions**:

1. **Created**: Task instantiated with unique ID, title, description, and `completed=False`
2. **Incomplete**: Active task awaiting completion (default state after creation)
3. **Complete**: Task marked as finished via mark_complete operation
4. **Deleted**: Task removed from storage (no longer accessible)

**Allowed Transitions**:

- Created → Incomplete (automatic on add_task)
- Incomplete → Complete (mark_complete operation)
- Complete → Incomplete (NOT supported in Phase I - no "uncomplete" operation)
- Any state → Deleted (delete_task operation works on all tasks)
- Incomplete ↔ Incomplete (update title/description)
- Complete ↔ Complete (update title/description - still allowed after completion)

**Invalid Transitions**:

- Complete → Incomplete: No "uncomplete" operation specified in requirements
- Deleted → Any: Deleted tasks cannot be restored (Phase I has no undo)

---

## Data Structure Design

### In-Memory Storage

**TodoManager Storage**:
```python
class TodoManager:
    def __init__(self):
        self._todos = []        # List of Todo objects
        self._next_id = 1       # Counter for ID generation
```

**Rationale**:
- List provides ordered storage
- `_next_id` counter ensures sequential IDs per FR-002
- No persistence (satisfies constitution principle II)

### Todo Class Structure

**Todo Object**:
```python
class Todo:
    def __init__(self, id: int, title: str, description: str = "", completed: bool = False):
        self.id = id
        self.title = title
        self.description = description
        self.completed = completed
```

**Design Decisions**:
- Simple class (not dataclass) for Phase I simplicity
- All attributes public (no getters/setters needed)
- `completed` defaults to `False` per FR-003
- `description` defaults to empty string per FR-011

---

## Relationships

### TodoManager ↔ Todo

**Relationship**: One-to-Many (Composition)

- One TodoManager instance manages many Todo objects
- TodoManager owns the lifecycle of Todo objects
- Todo objects do not reference TodoManager
- When TodoManager instance is destroyed, all Todo objects are garbage collected (in-memory constraint)

**Cardinality**:
- TodoManager: 1
- Todo: 0..* (zero to unlimited tasks)

**No Other Relationships**: Phase I has single entity (Todo) with no relationships between tasks.

---

## Validation Rules Summary

| Rule | Validation Point | Error Message | Handling |
|------|------------------|---------------|----------|
| Title not empty | add_task, update_task | "Title cannot be empty" | Return (False, message) |
| ID exists (update/delete/complete) | All ID-based operations | "Task ID {id} not found" | Return (False, message) |
| ID uniqueness | add_task (automatic) | N/A - enforced by counter | Counter increment |
| Description optional | add_task, update_task | N/A - always valid | Accept any string |

---

## Edge Cases Handling

### Empty Title
- **Input**: `title = ""`
- **Validation**: Rejected by add_task and update_task
- **Message**: "Title cannot be empty"

### Empty Description
- **Input**: `description = ""`
- **Validation**: Accepted (FR-011)
- **Behavior**: Store as empty string

### Whitespace-Only Title
- **Input**: `title = "   "`
- **Validation**: Should be rejected (treat as empty)
- **Implementation**: Strip whitespace before validation

### Non-Existent ID
- **Input**: `update_task(id=999, ...)` when ID 999 doesn't exist
- **Validation**: Check ID exists before operation
- **Message**: "Task ID 999 not found" (FR-014)

### Large ID Numbers
- **Input**: 1000+ tasks created
- **Validation**: None needed - Python integers have no practical limit
- **Behavior**: Continue generating sequential IDs

### Long Strings
- **Input**: Title/description with 1000+ characters
- **Validation**: Accepted (no length limits in Phase I)
- **Behavior**: Store as-is

---

## Data Integrity Constraints

### Enforced Constraints

1. **ID Uniqueness**: Counter-based generation guarantees uniqueness
2. **ID Sequential**: Counter increments ensure sequential order
3. **Type Safety**: Python type hints document expected types
4. **Non-Empty Title**: Validation in TodoManager enforces constraint

### NOT Enforced (Out of Scope)

1. **Duplicate Titles**: Allowed (no unique constraint on title)
2. **Maximum Task Count**: Unlimited (Phase I has no quota)
3. **String Length Limits**: None specified
4. **Special Characters**: All characters allowed in title/description

---

## Examples

### Valid Todo Objects

```python
# Minimal task (empty description allowed)
Todo(id=1, title="Buy milk", description="", completed=False)

# Complete task with description
Todo(id=2, title="Write report", description="Q4 financial summary", completed=False)

# Completed task
Todo(id=3, title="Call dentist", description="Schedule cleaning", completed=True)
```

### Invalid Scenarios (Caught by Validation)

```python
# Empty title - rejected by add_task
# User input: title=""
# Result: (False, "Title cannot be empty")

# Non-existent ID - rejected by update_task
# User input: update_task(id=999, title="New")
# Result: (False, "Task ID 999 not found")
```

---

## Compliance Mapping

| Functional Requirement | Data Model Element |
|------------------------|-------------------|
| FR-001: Create task with title and description | Todo attributes: title, description |
| FR-002: Unique sequential integer ID | TodoManager._next_id counter |
| FR-003: Four attributes (id, title, description, completed) | Todo class definition |
| FR-004: In-memory storage | TodoManager._todos list |
| FR-010: Title not empty | Validation in add_task/update_task |
| FR-011: Accept empty descriptions | No validation on description |

---

## Next Steps

Proceed to generate `contracts/console-interface.md` defining user interaction patterns and menu structure.
