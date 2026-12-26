# Maintaining the planning skill

## Change the source

Edit [SKILL.md](skills/prd-planning/SKILL.md) for instructions that apply to every project. Keep the [template](skills/prd-planning/references/prd-template.md) and [Fuspek example](skills/prd-planning/references/fuspek-prd.md) in `references/` so the skill works when installed on its own. Update [worked examples](docs/examples.md) and [evaluation cases](skills/prd-planning/evals/evals.json) when behavior changes.

Keep the skill directory, frontmatter `name`, and evaluation `skill_name` identical. Check that `SKILL.md` links resolve relative to the skill folder. If you add or rename a packaged file, update `FILES` in [the build script](scripts/build_zips.py).

## Validate and package

Run from the repository root. The first two commands use the [Skills CLI](https://github.com/vercel-labs/skills) and the [Agent Skills validator](https://github.com/agentskills/agentskills/tree/main/skills-ref). Packaging uses Python 3 with the standard library.

```sh
npx skills add . --list
skills-ref validate ./skills/prd-planning
python scripts/build_zips.py
```

The list should contain `prd-planning` once. The builder checks the evaluation file's skill name, rebuilds both archives, and compares each entry with its source. Include both refreshed ZIPs with changes to packaged files.

Test the [install instructions](docs/agents.md) in separate temporary projects. Extract `dist/planning-skill.zip` into one project root and `dist/prd-planning.zip` into the other project's `.agents/skills/` folder. Both should yield the same `.agents/skills/prd-planning/SKILL.md` and supporting files. Run `npx skills list -a opencode` in each project to verify discovery.

## Evaluate the output

For each case in [evals.json](skills/prd-planning/evals/evals.json), load the skill in a fresh session and send only `prompt`. Compare the result with `expected_output` and each item in `assertions`. Record the case ID and any failure. Rerun failed cases after changes.

For full PRDs, also check the seven headings in order, trace a requirement through its feature and flow, and verify that the document distinguishes agreed constraints from proposals. A request missing the project itself should receive a short clarification. Format validation does not evaluate these responses.
