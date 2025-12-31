---

description: "Task list for Todo CRUD (Phase I) implementation"
---

# Tasks: Todo CRUD (Phase I)

**Input**: Design documents from `/specs/001-todo-crud/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), data-model.md, contracts/console-interface.md

**Tests**: NOT requested in feature specification - test tasks excluded per template guidance

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below use single project structure per plan.md

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project directory structure with src/ and tests/ folders
- [X] T002 Create src/__init__.py to mark as Python package
- [X] T003 Create tests/__init__.py to mark test directory as package

**Checkpoint**: Project structure ready for implementation

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Create Todo data model class in src/models.py with id, title, description, completed attributes
- [X] T005 Create TodoManager class in src/todo_manager.py with __init__ method initializing _todos list and _next_id counter

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to create new tasks with title and description, receive unique ID confirmation

**Independent Test**: User runs application, adds task with title "Buy groceries" and description "Get milk and eggs", receives confirmation with task ID

### Implementation for User Story 1

- [X] T006 [US1] Implement add_task method in src/todo_manager.py that validates title not empty, strips whitespace, creates Todo with next ID, appends to _todos list, increments _next_id, returns (True, success message with ID)
- [X] T007 [US1] Add title validation in add_task to return (False, "Title cannot be empty") if title is empty or whitespace-only after stripping
- [X] T008 [US1] Add menu option 1 "Add Task" in src/main.py that prompts for title and description, calls todo_manager.add_task, displays success/error message

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Tasks (Priority: P2)

**Goal**: Enable users to see all tasks with ID, title, and completion status

**Independent Test**: User adds three tasks, views all tasks, sees list showing all three with IDs, titles, and completion status

### Implementation for User Story 2

- [X] T009 [US2] Implement list_tasks method in src/todo_manager.py that returns list of all Todo objects in _todos
- [X] T010 [US2] Add menu option 2 "View All Tasks" in src/main.py that calls list_tasks, formats and displays each task showing ID, title, description, and status (Complete/Incomplete), handles empty list with "No tasks available" message

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Task Complete (Priority: P3)

**Goal**: Enable users to mark tasks as completed by ID

**Independent Test**: User creates task, marks it complete by ID, views all tasks to confirm status changed from incomplete to complete

### Implementation for User Story 3

- [X] T011 [US3] Implement mark_complete method in src/todo_manager.py that finds task by ID, sets completed=True, returns (True, success message) or (False, "Task ID {id} not found") if ID invalid
- [X] T012 [US3] Add ID lookup helper method _find_task_by_id in src/todo_manager.py that iterates _todos list and returns Todo object or None
- [X] T013 [US3] Add menu option 5 "Mark Task Complete" in src/main.py that prompts for task ID, calls mark_complete, displays success/error message

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently

---

## Phase 6: User Story 4 - Update Task Details (Priority: P4)

**Goal**: Enable users to modify task title or description by ID

**Independent Test**: User creates task with title "Buy milk", updates it to "Buy milk and bread", views task to confirm change

### Implementation for User Story 4

- [X] T014 [US4] Implement update_task method in src/todo_manager.py that finds task by ID, validates new title if provided (not empty after strip), updates title and/or description if new values provided, returns (True, success message) or (False, error message) if ID invalid or title empty
- [X] T015 [US4] Add menu option 3 "Update Task" in src/main.py that prompts for task ID, new title (blank to keep), new description (blank to keep), calls update_task, displays success/error message

**Checkpoint**: At this point, User Stories 1-4 should all work independently

---

## Phase 7: User Story 5 - Delete Task (Priority: P5)

**Goal**: Enable users to remove tasks by ID

**Independent Test**: User creates task, deletes it by ID, views all tasks to confirm it no longer appears

### Implementation for User Story 5

- [X] T016 [US5] Implement delete_task method in src/todo_manager.py that finds task by ID, removes from _todos list, returns (True, success message) or (False, "Task ID {id} not found") if ID invalid
- [X] T017 [US5] Add menu option 4 "Delete Task" in src/main.py that prompts for task ID, calls delete_task, displays success/error message

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories and finalization

- [X] T018 [P] Implement main menu loop in src/main.py that displays menu options 1-6, reads user choice, routes to appropriate function, handles invalid choice with error message, repeats until choice 6 (Exit)
- [X] T019 [P] Add menu option 6 "Exit" in src/main.py that displays "Goodbye!" and breaks menu loop to terminate program
- [X] T020 [P] Add input validation in src/main.py menu to handle non-numeric input with "Invalid input. Please enter a number." error message
- [X] T021 [P] Add TodoManager instance initialization at start of src/main.py before menu loop
- [X] T022 [P] Add docstrings to all public methods in src/models.py documenting parameters and return values
- [X] T023 [P] Add docstrings to all public methods in src/todo_manager.py documenting parameters, return values, and error conditions
- [X] T024 Run full application test following quickstart.md examples to validate all 5 operations work end-to-end

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-7)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4 → P5)
- **Polish (Phase 8)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Uses Todo and TodoManager from foundation
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Uses _find_task_by_id helper but can be implemented independently
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - Uses _find_task_by_id helper (shared with US3)
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - Independent of other stories

### Within Each User Story

- Foundational tasks (T004-T005) must complete before any user story
- User story tasks can be implemented in sequence within each story
- Story-specific tasks don't block other stories
- Polish tasks (T018-T024) integrate all stories, so should be done last

### Parallel Opportunities

- All Setup tasks (T001-T003) can run in parallel
- Both Foundational tasks (T004-T005) can run in parallel (different files)
- Once Foundational phase completes, all five user stories can start in parallel (if team capacity allows)
- All Polish tasks marked [P] (T018-T023) can run in parallel (different concerns)

---

## Parallel Example: User Story Tasks

```bash
# After Foundational phase completes, launch user stories in parallel:

# Developer A: User Story 1 (P1 - Add Task)
Task: "Implement add_task method in src/todo_manager.py"
Task: "Add title validation in add_task"
Task: "Add menu option 1 in src/main.py"

# Developer B: User Story 2 (P2 - View Tasks)
Task: "Implement list_tasks method in src/todo_manager.py"
Task: "Add menu option 2 in src/main.py"

# Developer C: User Story 3 (P3 - Mark Complete)
Task: "Implement mark_complete method in src/todo_manager.py"
Task: "Add ID lookup helper method in src/todo_manager.py"
Task: "Add menu option 5 in src/main.py"

# All three developers work independently on different user stories
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup (T001-T003)
2. Complete Phase 2: Foundational (T004-T005) - CRITICAL
3. Complete Phase 3: User Story 1 (T006-T008)
4. Complete Phase 8: Polish for menu integration (T018-T021)
5. **STOP and VALIDATE**: Test User Story 1 independently
6. Deploy/demo if ready (minimal but functional todo app)

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP - can add tasks!)
3. Add User Story 2 → Test independently → Deploy/Demo (can view tasks)
4. Add User Story 3 → Test independently → Deploy/Demo (can mark complete)
5. Add User Story 4 → Test independently → Deploy/Demo (can update)
6. Add User Story 5 → Test independently → Deploy/Demo (full CRUD)
7. Add Polish tasks → Final release
8. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together (T001-T005)
2. Once Foundational is done:
   - Developer A: User Story 1 (T006-T008)
   - Developer B: User Story 2 (T009-T010)
   - Developer C: User Story 3 (T011-T013)
3. Continue with User Stories 4 and 5
4. Integrate with Polish tasks (T018-T024)
5. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files/concerns, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Tests NOT included per feature specification (no TDD requirement)
- All file paths use src/ and tests/ per single project structure
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence

---

## Task Count Summary

- **Total Tasks**: 24
- **Setup**: 3 tasks
- **Foundational**: 2 tasks
- **User Story 1 (P1)**: 3 tasks
- **User Story 2 (P2)**: 2 tasks
- **User Story 3 (P3)**: 3 tasks
- **User Story 4 (P4)**: 2 tasks
- **User Story 5 (P5)**: 2 tasks
- **Polish**: 7 tasks

**Parallel Opportunities**: 13 tasks marked [P] can run in parallel with proper team organization

**MVP Scope**: 15 tasks (Setup + Foundational + US1 + Polish integration = T001-T008 + T018-T021)
