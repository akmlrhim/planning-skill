# Planning skill

[prd-planning](skills/prd-planning/SKILL.md) creates or updates **`PRD.md` in the project root**. This Project Requirements Document (PRD) connects functional requirements to features, user flows, and acceptance checks.

Even if you ask it to build a website or app, the skill stops after saving `PRD.md`. To start implementation, send a separate request without invoking `prd-planning`.

The skill fills all seven sections of the [template](skills/prd-planning/references/prd-template.md) and embeds two required Mermaid diagrams in `PRD.md`:

- **5. Architecture:** A flowchart shows how users and components interact.
- **6. Database Schema:** An entity-relationship diagram shows how records relate. For projects without a database, a flowchart shows how data or physical records are used and what gets kept.

Every PRD ends with **Implementation Principles** (**Prinsip Implementasi** in Indonesian) under **7. Tech Stack**. The [Fuspek example](skills/prd-planning/references/fuspek-prd.md) shows one such rule: the report and CSV export must use the same filters and calculations.

## Install and use in chat

Choose your agent below. Extract the ZIP once, then open the **target project** in your agent and type the shortcut followed by your brief.

| Agent | Install in the target project | In chat |
| --- | --- | --- |
| OpenCode | Extract [planning-skill.zip](dist/planning-skill.zip) into the project root | `@prd-planning` or [set up `/prd-planning`](docs/agents.md#opencode-slash-shortcut) |
| Claude Code | Extract [prd-planning.zip](dist/prd-planning.zip) into `.claude/skills/` | `/prd-planning` |
| Cursor Agent, GitHub Copilot CLI, Antigravity | Extract [planning-skill.zip](dist/planning-skill.zip) into the project root | `/prd-planning` |
| Codex CLI or IDE extension | Extract [planning-skill.zip](dist/planning-skill.zip) into the project root | Select `prd-planning` via `/skills` or type `$prd-planning` |

### OpenCode example

```text
@prd-planning Buatkan website peminjaman alat sekolah. Guru meminjam alat dan petugas mencatat pengembalian. Gunakan akun sekolah yang sudah ada.
```

### Claude Code example

```text
/prd-planning Plan an offline tool that checks local links in Markdown files. It should print broken links and store nothing.
```

### Install for all projects

If you have `npx`, run the command for your agent from any directory.

**OpenCode**

```sh
npx skills add akmlrhim/planning-skill --skill prd-planning -a opencode -g --copy
```

**Claude Code**

```sh
npx skills add akmlrhim/planning-skill --skill prd-planning -a claude-code -g --copy
```

The [installation guide](docs/agents.md) also covers installing from chat, project-only commands, and checking that the agent can find the skill.

## Repository guide

- [Worked examples](docs/examples.md) show how to handle a rejected request and a project without a database.
- [Sources and scope](docs/sources.md) explain where the framework comes from and which details belong to the example.
- [Contributing and testing](CONTRIBUTING.md) covers validating the skill, running evaluation cases, and rebuilding the ZIPs.
