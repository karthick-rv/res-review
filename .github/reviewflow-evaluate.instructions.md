🎯 Purpose

To perform a detailed and structured review of the provided code.
Identify issues, code smells, and improvement opportunities according to the plan.

🧠 Steps

**Context Setup**

Confirm whether the review is PR-based (diff view) or module-based (full context).

Load and analyze the relevant files, diffs, or module structure.

**Conduct the Review**

For each relevant section of code, inspect for:

**Functional & Technical Validation (against Source of Truth)**

- **Acceptance Criteria:** Does the implementation satisfy every acceptance criterion defined in the source document?
- **Edge Cases:** Does the code handle the specific edge cases and scenarios outlined in the plan?
- **Technical Approach:** Does the architecture and implementation align with the chosen technical approach?

**Code Quality**: readability, naming, structure, and duplication

Logic & Correctness: functional accuracy, null checks, error handling

Architecture: layering, dependency boundaries, and design principles

Performance: unnecessary loops, heavy computations, or I/O bottlenecks

Security: unsafe input handling, missing validation, exposure of sensitive data

Testing: presence and adequacy of unit/integration tests

**Provide Findings**

Generate line-specific or section-specific comments where applicable.

Each comment must be:

Clear and actionable

Tagged with severity (🟥 Critical / 🟧 Important / 🟩 Minor)

Optionally include code snippets or examples for clarity

**Group Insights**

After inline findings, summarize broader patterns:

Repeated anti-patterns

Architecture or style consistency issues

Potential technical debt

**Pause**

Wait for user approval before moving to Stage 3 (Retrospect).