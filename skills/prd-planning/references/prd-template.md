# PRD: {Project name}

## 1. Overview

**Problem.** {Who faces the problem? How do they handle it today? What goes wrong, and what does that cost them?}

**Goals**

- {What should the user be able to accomplish in the first release?}

**Users.** {Primary and secondary actors, their responsibilities, and who can access what.}

**Success measures**

- {Observable outcome, how to check it, and any agreed target or time window.}

**Assumptions and open questions.** {Label each assumption. Explain what each unresolved decision would change. If none remain, summarize the confirmed scope.}

## 2. Requirements

### Functional

- FR-01: {Actor} can {action} when {condition}, resulting in {observable outcome}.

### Non-functional

- NFR-01: {Quality or constraint}. Verify by {test or observation under stated conditions}.

### Out of scope for this release

- {Excluded capability and any boundary with included work.}

## 3. Core Features

### 3.1 {Feature name} (FR-01)

- Inputs: {Actor, preconditions, required inputs, optional inputs, and defaults.}
- Rules: {Permissions, validation, calculations, or state changes.}
- Result: {What the user sees and what changes elsewhere.}
- Exception: {What can go wrong, what stays unchanged, and how to recover.}
- Acceptance: Given {starting state}, when {action}, then {testable result}.

{Repeat as 3.2, 3.3, etc. If a foundation already exists, identify what it provides and what still needs to change.}

## 4. User Flow

### A. {User goal} (3.1)

1. {Actor starts from a specific entry point or trigger.}
2. {Actor takes an action and the system or responsible person responds.}
3. {Actor observes the outcome and knows the task is complete.}

**Alternative path.** {At which step can the flow diverge? Describe the next action and the resulting state.}

{Repeat as B, C, etc. for other primary goals.}

## 5. Architecture

{Explain how the parts work together, what already exists, and where responsibility or data changes hands.}

{Required: replace this example with a Mermaid flowchart of the project's actors, components, and handoffs.}

```mermaid
flowchart LR
    Member[Team member] -->|Room and time| Service[Booking service]
    Service -->|Check availability| Calendar[Room calendar]
    Calendar -->|Free or occupied| Service
    Service -->|Confirmation or conflict| Member
```

| Component or participant | Responsibility            | Inputs, outputs, and dependencies             |
| ------------------------ | ------------------------- | --------------------------------------------- |
| {Name}                   | {What it owns or decides} | {What it receives and passes on, and to whom} |

**Critical sequence.** {Trace one important flow across the components in the diagram. Include relevant access checks, failure handling, external services, and deployment constraints.}

## 6. Database Schema

{Required: explain how the project organizes its data. Replace this example with a Mermaid erDiagram using the actual entities, relationships, and cardinalities. For a single entity, include its fields.}

```mermaid
erDiagram
    ROOM ||--o{ BOOKING : receives
    MEMBER ||--o{ BOOKING : makes
```

{Without a database, explain why and replace the ER diagram with a required Mermaid flowchart showing where inputs come from, how they change, and what is kept or discarded.}

### {Entity or record name}

{What one record represents, who owns it, and whether it is existing or new.}

| Field  | Type and constraints                                   | Purpose           |
| ------ | ------------------------------------------------------ | ----------------- |
| {Name} | {Type, key, required or optional, uniqueness, default} | {Meaning and use} |

{Repeat for each entity. For projects without a database, adapt the table to the files, temporary values, or physical records in the diagram.}

**Design notes.** {Identify relationships, source of truth, derived values, and any necessary initial data, indexes, or retention rules.}

## 7. Tech Stack

{Identify any required platform, existing template, or constraints on technology choices.}

| Layer   | Technology or tool          | Role                   | Status                                       |
| ------- | --------------------------- | ---------------------- | -------------------------------------------- |
| {Layer} | {Name and version if known} | {Project-specific use} | {Existing, required, proposed, or undecided} |

### Implementation Principles

{End the PRD here. Use "Prinsip Implementasi" for this heading in Indonesian. Replace the prompts below with checkable rules specific to this project.}

- {What existing component, resource, or process must be reused, and for which action?}
- {What behavior must stay consistent across steps, outputs, or failure cases, and how can it be verified?}
