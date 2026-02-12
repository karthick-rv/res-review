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