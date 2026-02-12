Guide Name: ReviewFlow

Usage examples

Use ReviewFlow to review PR changes
Use ReviewFlow to review payment module
Use ReviewFlow to review code changes in billing-service

📁 Files
Stage	File Name	Purpose
Stage 1	reviewflow-plan.instructions.md	Plan the code review — identify the type (PR/module), scope, objectives, and quality focus.
Stage 2	reviewflow-evaluate.instructions.md	Execute the review — analyze code line-by-line (for PR) or structure-by-structure (for module).
Stage 3	reviewflow-retrospect.instructions.md	Summarize insights, highlight key findings, and propose follow-up actions or improvements.
⚙️ Behavior (Step-by-Step Flow)
Stage 1: Plan (reviewflow-plan.instructions.md)

Detect whether the review is for a PR or a module, based on the user’s input.

If PR → gather context about changed files, commit messages, and diff summary.
If Module → gather file structure, responsibilities, and dependency graph.

Define the review goals, such as:

Code correctness and logical soundness

Code style and readability

Maintainability, scalability, and performance impact

Test coverage and edge cases

Output a concise plan outlining what will be inspected and how feedback will be structured.

Wait for user approval before moving to the next stage.

Stage 2: Evaluate (reviewflow-evaluate.instructions.md)

Analyze the actual code (PR diff or full module).

Check for:

Code quality — naming, readability, structure

Bugs or anti-patterns — logical errors, bad practices

Best practices — SOLID, DRY, error handling, logging

Performance — unnecessary complexity or inefficiencies

Security and correctness — input validation, data handling

Generate actionable comments for each relevant line or section.

Wait for approval before proceeding to the retrospective.

Stage 3: Retrospect (reviewflow-retrospect.instructions.md)

Summarize key review findings.

Categorize issues as:

🟥 Critical — must fix before merge

🟧 Important — should fix soon

🟩 Minor — nice-to-have or future improvement

Provide an overall review summary:

Review scope and focus

Overall code quality rating

General suggestions for team-wide improvement

Conclude the review and optionally propose a "next iteration" if major redesign is needed.




🎯 Purpose

To define a clear, structured plan for performing a code review.
Determine whether the review will focus on a Pull Request (PR) or an entire Module, outline the scope, set objectives, and define success criteria before proceeding.

🧠 Steps

**Identify Review Context**

Detect from the user’s prompt whether the review is for:

PR-Focused Mode: reviewing a specific Pull Request or set of code changes.

Module-Focused Mode: reviewing the design, structure, and quality of an entire code module or feature.

Summarize what files, folders, or commits are under review.

**Identify Source of Truth**

- Locate and link the primary requirements document for this change (e.g., Jira ticket, user story, `_exploration_notes.md`, or technical design document).
- This document will serve as the primary reference for validating the implementation's correctness.

**Clarify Objectives**
Define what aspects should be prioritized during the review, such as:

Code readability and maintainability

Logical correctness and bug detection

Code consistency and standard compliance

Security, performance, and scalability

Test coverage and reliability

**Define Review Deliverables**

Outline what outputs the reviewer will produce:

Inline comments and suggestions

Summary report of key issues

Severity categorization (Critical / Major / Minor)

Optional improvement plan

**Prepare Evaluation Framework**

Set criteria to be used during evaluation:

🧩 Design patterns and modularity

🧠 Code clarity and naming

⚡ Performance and resource efficiency

🛡️ Security and validation

🧪 Test adequacy

**Output**

Present a short structured plan covering:

Type of review (PR / Module)

Review scope summary

Review focus areas

Deliverable expectations

**Pause**

Wait for user confirmation before starting Stage 2 (Evaluate).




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


🎯 Purpose

To summarize the review process, highlight key findings, and provide actionable next steps.
The goal is to consolidate insights and guide future improvement, both for this code and for the development team’s practices.

🧠 Steps

**Summarize Review Scope**

Specify whether the review was PR-focused or module-focused.

Summarize what was analyzed (files, components, or feature scope).

**Highlight Key Findings**

Group issues by severity:

🟥 Critical — must be fixed before merge or release

🟧 Important — should be addressed soon

🟩 Minor — low-priority or optional improvements

**Provide Overall Assessment**

Rate overall code health (Excellent / Good / Needs Improvement / Poor).

Mention overall maintainability, clarity, and scalability.

- **Requirements Fulfillment:** Provide a concluding statement on whether the implementation successfully meets the goals and requirements outlined in the source of truth document.

**Propose Recommendations**

Specific improvement steps (code-level or architectural).

Suggestions for coding standards, test strategy, or documentation.

**Teamwide Insights (Optional)**

Note recurring issues that could indicate a process gap (e.g., missing lint rules, lack of tests, unclear ownership).

**Output**

Deliver a well-structured review summary report including:

Review scope

Key findings with severities

Recommendations

Optional next-iteration actions

**End**

Mark the review process as complete.

Optionally await user feedback or request to start a re-review.