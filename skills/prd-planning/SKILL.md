---
name: prd-planning
description: Draft or revise a seven-section Project Requirements Document (PRD) from a project idea, feature request, or brief. Use for project planning, MVP scope, requirements, and user flows, including requests such as "buat PRD", "rencanakan proyek", or "susun kebutuhan aplikasi".
---

# Plan a project with a PRD

Write a Markdown Project Requirements Document (PRD) that explains who needs the project, what the first release includes, and how to verify that it works. Stay within planning unless the user also requests implementation.

## Understand the brief

1. Identify the problem, affected people, current workaround, desired outcome, and first-release boundaries. Separate the target project from any example supplied for style.
2. Check the supplied notes and any relevant project docs, manifests, or schema. Distinguish what already exists, what the user requires, what you propose, and what remains open. Flag conflicts that affect scope or feasibility.
3. If the project itself is missing, ask what to plan and for whom. Otherwise ask only questions whose answers would change the core workflow, permissions, or scope. Group them in one short round. If the user wants an immediate draft, state assumptions and open questions where they matter.

## Write the document

Read [the PRD template](references/prd-template.md) relative to this skill. Use its seven numbered sections in order: Overview, Requirements, Core Features, User Flow, Architecture, Database Schema, and Tech Stack. Match the requested language, otherwise the language of the project brief. Translate the prompts and labels as needed. Keep the English section titles unless the user asks to localize them.

- Describe the smallest release that achieves the stated outcome. Preserve explicit exclusions and fixed constraints. Never invent a target, deadline, budget, installed dependency, or stakeholder decision.
- Give each requirement a stable ID. Cite the relevant IDs in each numbered feature. Include an observable acceptance check and cover failure or recovery where it matters.
- Organize flows by user goal. Label them A, B, C, and so on. Reference the features used in each flow by number. Let the brief determine how many features and flows to include.
- Describe existing foundations separately from new work. When technology is undecided, explain the needed capability and label any recommendation as a proposal.
- Adapt the technical sections to the project. For a file-based tool, describe the file contract. For a non-software project, describe responsibilities and handoffs in Architecture, records in Database Schema, and tools or resources in Tech Stack. If a section truly does not apply, explain why in one sentence.
- Use diagrams only when they clarify a dependency, sequence, or relationship. Keep the text understandable without a diagram renderer.

Read [the Fuspek PRD](references/fuspek-prd.md) only if a worked example helps. It illustrates the level of detail and Indonesian phrasing. Derive all users, features, calculations, storage, and technology choices from the current project.

## Check and deliver

- Trace each goal to a functional requirement, feature, and flow. Check that each non-functional requirement has a way to verify it. Resolve contradictory names, permissions, calculations, and data types.
- Check the main flow against one concrete example, including a boundary or failure case. When several outputs use the same data, check that the same rules produce the same result.
- Remove all template prompts, unused rows, and copied formatting artifacts. Keep unresolved decisions visible and distinguish them from agreed scope.
- For a revision, preserve valid decisions and IDs and update all affected sections. For a saved document, use the requested path or `PRD.md` in the project root. Protect unrelated existing files. For a chat draft or read-only task, return the PRD inline.
