<!--
Sync Impact Report:
- Version: NEW (no prior version) → 1.0.0
- Type: MAJOR (initial ratification)
- Modified Principles: N/A (initial creation)
- Added Sections: All core principles, Quality Rules, Mandatory Rules, Governance
- Removed Sections: None
- Templates Requiring Updates:
  ✅ plan-template.md - Constitution Check section references this file
  ✅ spec-template.md - Requirements align with Phase I scope
  ✅ tasks-template.md - Task structure aligns with single-responsibility principle
- Follow-up TODOs: None
-->

# Todo App Phase I Constitution

## Core Principles

### I. Spec-Driven Development (NON-NEGOTIABLE)
All features MUST originate from written specifications. No implementation may begin without:
- A complete feature specification in `specs/<feature>/spec.md`
- User stories with acceptance criteria
- Success criteria defined

**Rationale**: Prevents scope creep and ensures every line of code maps to a documented requirement. This is the foundation of disciplined software development.

### II. In-Memory Only
The application MUST store all data exclusively in memory during runtime. The following are PROHIBITED:
- File I/O operations for persistence
- Database connections or queries
- Any form of data serialization/deserialization for storage

**Rationale**: Phase I focuses on core logic correctness without the complexity of persistence layers. This constraint forces clear data structure design and makes testing deterministic.

### III. Console Interface
User interaction MUST occur exclusively through the terminal/console:
- Text-based input via `input()` or command-line arguments
- Text-based output via `print()` to stdout
- Errors to stderr

The following are PROHIBITED:
- GUI frameworks (tkinter, PyQt, etc.)
- Web frameworks (Flask, FastAPI, Django, etc.)
- Any graphical components

**Rationale**: Console interfaces are simple, testable, and eliminate UI complexity during initial development.

### IV. Python Only
All code MUST be written in Python 3.x. The following are PROHIBITED:
- External language bindings (C extensions, Rust modules, etc.)
- Code generation from other languages
- Shell script execution for core logic

Standard library usage is ENCOURAGED. Third-party libraries are DISCOURAGED unless absolutely necessary and justified.

**Rationale**: Single-language constraint reduces toolchain complexity and ensures consistent development experience.

### V. Single Responsibility
Every function MUST have exactly one reason to change:
- Functions perform one clear operation
- Classes represent one cohesive concept
- Modules group related single-responsibility units

**Rationale**: Single responsibility enables independent testing, reduces coupling, and makes code readable and maintainable.

### VI. Graceful Error Handling
The application MUST handle errors without crashing:
- Invalid user input returns clear error messages
- Exceptional conditions are caught and reported
- Users can recover from errors and continue

Error messages MUST:
- Clearly describe what went wrong
- Suggest corrective action when possible
- Never expose implementation details or stack traces to end users

**Rationale**: Production software must be resilient. Graceful degradation improves user experience and simplifies debugging.

## Mandatory Rules

### Scope Constraints
- **Python only**: No other programming languages
- **In-memory data**: No persistence mechanisms
- **Console-based**: No UI frameworks
- **Single-user**: No multi-user or concurrency considerations

### Development Process
- **Spec-driven**: All features start with written specifications
- **No feature additions**: Only implement what is explicitly specified
- **Test acceptance criteria**: Each feature must satisfy its defined success criteria

### Prohibited Technologies
- AI/ML libraries (no LLM integrations, no embeddings, no agents)
- Model Context Protocol (MCP) servers or clients
- Cloud services (no API calls to external services)
- Web frameworks or HTTP servers
- Database systems (SQL or NoSQL)

## Quality Rules

### Code Readability
Code MUST be understandable by developers of average skill:
- Use descriptive variable and function names
- Avoid clever tricks or obscure language features
- Include docstrings for public functions
- Keep functions short (prefer <20 lines)

### Testability
Code MUST be structured for easy testing:
- Functions return values rather than print directly when possible
- Side effects are isolated and explicit
- Input validation is separate from business logic

### Error Messages
Error output MUST be helpful:
- State what operation failed
- Indicate why it failed
- Suggest what the user can do to fix it

## Success Criteria

### Completeness
- All features from specifications are implemented
- All acceptance criteria pass
- No specified functionality is missing

### Correctness
- Application executes without crashes
- Error conditions are handled gracefully
- Business logic matches specification requirements

### Quality
- Code is readable and maintainable
- Functions follow single responsibility principle
- Error messages are clear and actionable

## Governance

### Amendment Process
Constitution changes require:
1. Written proposal documenting the change and rationale
2. Approval from project stakeholders
3. Update of this constitution file with new version number
4. Migration plan for any affected code or specifications

### Compliance
All code reviews MUST verify:
- No violations of scope constraints
- Adherence to quality rules
- Spec-driven development process followed

Any complexity not required by specifications MUST be justified in writing before implementation.

### Versioning
This constitution follows semantic versioning:
- **MAJOR**: Backward-incompatible governance changes or principle removals
- **MINOR**: New principles or material expansions of guidance
- **PATCH**: Clarifications, wording fixes, non-semantic refinements

**Version**: 1.0.0 | **Ratified**: 2025-12-29 | **Last Amended**: 2025-12-29
