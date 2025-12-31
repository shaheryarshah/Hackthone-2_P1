# Research: Todo CRUD (Phase I)

**Feature**: Todo CRUD Operations
**Date**: 2025-12-29
**Phase**: 0 - Outline & Research

## Overview

This document captures research decisions for implementing a console-based Todo CRUD application in Python following Phase I constitutional constraints.

## Research Questions & Decisions

### 1. Data Storage Approach

**Question**: What in-memory data structure should store todo items?

**Decision**: Python list for storage with sequential integer IDs

**Rationale**:
- List provides ordered storage with index-based access
- Sequential IDs can be generated using counter or len(list) + 1
- Direct index lookup would be inefficient for ID-based operations, so linear search is acceptable for Phase I scale
- Dictionary alternative (id: todo mapping) offers O(1) lookup but adds complexity
- Phase I scope (single-user, in-memory, <1000 tasks) makes list performance acceptable

**Alternatives Considered**:
- Dictionary with ID keys: Better lookup performance but overkill for Phase I scale
- Queue/deque: Inappropriate - need random access by ID, not FIFO
- Set: Cannot maintain ordering or allow duplicate titles

**Implementation Note**: Use list with linear search for ID lookups. Each Todo object stores its own ID.

---

### 2. ID Generation Strategy

**Question**: How should unique sequential integer IDs be generated?

**Decision**: Counter-based ID generation with class-level tracking

**Rationale**:
- FR-002 requires "unique sequential integer ID starting from 1"
- Counter ensures sequential IDs even after deletions (no ID reuse)
- Class-level counter persists across Todo object creation
- Simpler than computing max(existing_ids) + 1 on each addition

**Alternatives Considered**:
- UUID/GUID: Violates "integer ID" requirement from spec
- Auto-incrementing from list length: Fails after deletions (ID gaps cause issues)
- Max existing ID + 1: Works but requires iteration through all tasks on each add

**Implementation Note**: TodoManager class maintains `next_id` counter, initialized to 1, incremented after each task creation.

---

### 3. Console Interface Pattern

**Question**: What console interaction pattern best supports the five CRUD operations?

**Decision**: Menu-driven loop with numbered options and submenus for operations requiring input

**Rationale**:
- SC-006 requires users to complete first task creation "without documentation by following prompts"
- Numbered menu provides clear options (1. Add Task, 2. View Tasks, etc.)
- Input prompts guide users through multi-field operations (title, description)
- Loop continues until explicit exit, satisfying FR-013 (graceful handling without crashes)
- Standard console application pattern familiar to users

**Alternatives Considered**:
- Command-line arguments (e.g., `python main.py add "title" "desc"`): Less discoverable, harder for first-time users
- Single-letter commands (a/v/u/d/c): Cryptic, violates SC-006 discoverability requirement
- Natural language parsing: Overkill for Phase I, adds complexity

**Implementation Note**: Main loop displays menu, reads choice, calls appropriate TodoManager method, displays result, repeats.

---

### 4. Error Handling Strategy

**Question**: How should errors be communicated to users while satisfying graceful handling requirements?

**Decision**: Return tuple (success: bool, message: str) from all TodoManager operations

**Rationale**:
- FR-009, FR-014 require clear error messages with invalid IDs included
- FR-013 requires graceful handling without crashes
- Exceptions for control flow would complicate main loop
- Tuple return pattern separates success/failure from message content
- Main loop can display message and continue regardless of operation outcome

**Alternatives Considered**:
- Exceptions: Require try/catch blocks in main loop, less explicit control flow
- Print directly from TodoManager: Violates single responsibility (manager shouldn't handle output)
- Status codes: Less Pythonic than boolean flag

**Implementation Note**: All TodoManager methods return `(True, "Success message")` or `(False, "Error message")`. Main loop prints message and continues.

---

### 5. Input Validation Approach

**Question**: Where should input validation occur (main loop vs. TodoManager)?

**Decision**: Validation in TodoManager with detailed error messages

**Rationale**:
- FR-010 requires title non-empty validation
- FR-011 allows empty descriptions
- Single responsibility: validation is business logic, belongs in TodoManager
- Testability: easier to unit test validation in manager than in UI loop
- Consistency: all validation errors return through same (bool, str) pattern

**Alternatives Considered**:
- Validation in main loop: Duplicates logic if multiple interfaces added later
- Silent failure: Violates FR-009 (must display clear error messages)
- Validation in Todo model: Model should be simple data container

**Implementation Note**: TodoManager validates inputs before operations, returns (False, "Title cannot be empty") for validation failures.

---

### 6. Todo Data Model Design

**Question**: Should Todo be a class, dataclass, or dictionary?

**Decision**: Simple class with `__init__` method

**Rationale**:
- FR-003 specifies four attributes: id, title, description, completed
- Class provides type clarity and encapsulation
- `__init__` method initializes all fields with defaults (completed=False)
- No need for dataclass complexity in Phase I (only 4 fields)
- Standard Python approach, readable for developers of average skill

**Alternatives Considered**:
- Dataclass: Adds decorator complexity without significant benefit for 4 fields
- Dictionary: Less type-safe, no default values, prone to typos
- NamedTuple: Immutable, incompatible with update operations

**Implementation Note**: Todo class with `__init__(self, id, title, description, completed=False)` and simple attribute access.

---

### 7. Testing Strategy

**Question**: What testing approach satisfies acceptance criteria validation?

**Decision**: Three-layer testing - unit tests for model/manager, integration tests for user scenarios

**Rationale**:
- Each user story has acceptance scenarios that must be validated
- Unit tests verify CRUD operations in isolation
- Integration tests verify complete user journeys (e.g., create → view → update → delete)
- Separation enables independent testing per constitution principle V

**Test Structure**:
- `test_models.py`: Todo object creation, attribute access
- `test_todo_manager.py`: Each CRUD operation with valid/invalid inputs
- `test_integration.py`: Complete user scenarios from spec

**Alternatives Considered**:
- Manual testing only: Cannot systematically verify all acceptance criteria
- Integration tests only: Harder to isolate failures
- Contract tests: Overkill for console application with no external interfaces

---

## Key Architectural Decisions

### Module Separation (Single Responsibility)

**Decision**: Three-module architecture
- `models.py`: Todo data class (data structure only)
- `todo_manager.py`: TodoManager class with CRUD logic and validation
- `main.py`: Console interface, menu loop, user I/O

**Rationale**: Each module has single responsibility, enabling independent testing and satisfying constitution principle V.

---

### State Management

**Decision**: TodoManager maintains list of Todo objects as instance variable

**Rationale**:
- Encapsulates storage implementation (list)
- Allows future extension (multiple TodoManager instances if needed)
- State exists only while TodoManager instance exists (in-memory constraint satisfied)

---

### User Experience Flow

**Decision**: Menu → Input → Confirmation → Menu (repeat)

**Flow Example**:
```
=== Todo App ===
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Exit

Choice: 1
Title: Buy groceries
Description: Get milk and eggs
✓ Task created with ID 1

[Menu repeats]
```

**Rationale**: Clear feedback loop satisfies SC-002 (clear feedback for every operation) and SC-006 (first task creation without documentation).

---

## Phase I Constraints Compliance

✅ **Python Only**: All implementation in Python 3.x standard library
✅ **In-Memory Only**: List of Todo objects, no file I/O or database
✅ **Console Interface**: Text-based menu and prompts via input()/print()
✅ **Single Responsibility**: Three modules with distinct responsibilities
✅ **Graceful Errors**: Tuple return pattern enables error display without crashes
✅ **Spec-Driven**: Every decision maps to functional requirement or success criterion

---

## Open Questions

None. All technical decisions resolved and documented above.

---

## Next Steps

Proceed to Phase 1: Design & Contracts
- Generate `data-model.md` with Todo entity specification
- Generate `contracts/console-interface.md` with menu and operation specifications
- Generate `quickstart.md` with usage examples
