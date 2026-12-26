# Install and invoke `prd-planning`

Install once in the project where you want to write a PRD, or install globally to use it across projects. Back up local edits to an existing `prd-planning` installation before replacing it.

## Choose your agent

| Agent | Skills CLI ID | Project skills directory | How to invoke in chat |
| --- | --- | --- | --- |
| [OpenCode](https://opencode.ai/docs/skills/) | `opencode` | `.agents/skills/` or `.opencode/skills/` | Mention `@prd-planning` with your brief. |
| [Claude Code](https://code.claude.com/docs/en/skills) | `claude-code` | `.claude/skills/` | Start the message with `/prd-planning`. |
| [Cursor Agent](https://cursor.com/docs/context/skills) | `cursor` | `.agents/skills/` | Type `/`, search for `prd-planning`, and select it. |
| [GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills) | `github-copilot` | `.agents/skills/` | Include `/prd-planning` in your prompt. |
| [Antigravity](https://antigravity.google/docs/skills) | `antigravity` | `.agents/skills/` | Start the message with `/prd-planning`. |
| [Codex CLI or IDE extension](https://developers.openai.com/codex/skills/) | `codex` | `.agents/skills/` | Choose `prd-planning` from `/skills` or mention `$prd-planning`. |

## Ask your agent to install it

If your agent can copy local files, open the target project and paste the following prompt. Adjust the source path to your local copy of this repository. For Claude Code, change the destination to `.claude/skills/prd-planning/`.

```text
Copy the entire folder ../planning-skill/skills/prd-planning/ into this project's .agents/skills/prd-planning/ directory. Stop if that destination already exists. Verify that SKILL.md and references/prd-template.md are both present in the installed folder.
```

Once installed, [try a chat prompt](#try-it-in-chat).

## Install from a ZIP

- **Project ZIP:** For agents that read `.agents/skills/`, extract [planning-skill.zip](../dist/planning-skill.zip) directly into the target project root. It includes `.agents/skills/prd-planning/SKILL.md`.
- **Standalone ZIP:** Extract [prd-planning.zip](../dist/prd-planning.zip) into the skills directory from the table. Create the directory if needed. For Claude Code, the final path is `.claude/skills/prd-planning/SKILL.md`.

You can also copy the entire [prd-planning folder](../skills/prd-planning/) into the same skills directory. Keep `references/` and `evals/` beside `SKILL.md`.

## Install from the terminal

For **one project**, run the commands below in the target project. Replace `opencode` with your agent's ID from the table.

```sh
npx skills add akmlrhim/planning-skill --skill prd-planning -a opencode -p --copy
npx skills list -a opencode
```

To install from a local copy, replace `akmlrhim/planning-skill` with its path, for example `../planning-skill`.

For **all projects**, run these commands from this repository's root. This example installs for Claude Code:

```sh
npx skills add . --skill prd-planning -a claude-code -g --copy
npx skills list -a claude-code -g
```

Look for `prd-planning` in the list. See the [Skills CLI agent directory table](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) for more agents and global locations.

## Try it in chat

Open the target project. Type the shortcut in the agent's **chat input**, select the skill if a menu appears, then add the problem and intended users. For example:

**OpenCode**

```text
@prd-planning Buatkan website pemesanan ruang rapat untuk tim kami. Cegah pemesanan ganda.
```

**Claude Code**

```text
/prd-planning Build a meeting room booking website for our team. Prevent double bookings.
```

Both prompts produce only `PRD.md` in the project root. Check that all seven sections are filled and that the acceptance criteria cover overlapping bookings. Section 5 diagrams the booking flow through the system. Section 6 diagrams how rooms and bookings relate. Section 7 ends the document with implementation principles, such as checking availability again before confirming a booking.

To build the website, send a separate request without the skill. If the agent cannot write files, it returns the contents of `PRD.md` in chat and tells you the file was not saved.

## OpenCode slash shortcut

[OpenCode through an ACP client](https://opencode.ai/docs/cli/acp/#commands) accepts `/prd-planning` directly when no command claims that name. In the OpenCode terminal, use `@prd-planning` or add a [custom command](https://opencode.ai/docs/commands/) if you want the slash shortcut.

After installing the skill, create `.opencode/commands/prd-planning.md` in the **target project** with this content:

```md
Load the `prd-planning` skill. Use the brief below to create or update only `PRD.md` in the project root. Stop before implementation.

$ARGUMENTS
```

Now enter `/prd-planning` followed by your brief. OpenCode passes everything after the command to `$ARGUMENTS`. For a global shortcut, use `~/.config/opencode/commands/prd-planning.md` with a global skill installation.

## If the shortcut is missing

- Confirm your agent opened the project where you installed the skill. In OpenCode, `/reload` refreshes the configuration.
- Check that the skills directory contains `prd-planning/SKILL.md` directly. An extra enclosing folder can prevent discovery.
- If the skill loads but cannot read the template, restore `references/prd-template.md` inside the installed skill folder.
