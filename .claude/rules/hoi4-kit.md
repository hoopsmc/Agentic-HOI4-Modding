# HOI4 modding kit

This folder is a mod with Agentic HOI4 Modding, or the kit's own source, whose rules are in `AGENTS.md`. `CLAUDE.md` normally holds its rules. If yours has a section "Required Reading Before Any Change", you have them and this file adds nothing.

If it has not, the mod kept its own `CLAUDE.md`. That file wins wherever the two differ, and the kit's rules hold for the rest:

- Before you change anything, open `.claude/skills/hoi4-project-rules/SKILL.md`, keep its "Rules that never wait for a reference", and read the reference it names for the task.
- Before you write or change a kind of content, open the skill that owns it: `hoi4-events`, `hoi4-focus-trees`, `hoi4-decisions-missions`, `hoi4-localisation` and the others you were offered. For a new mod, nation, focus tree or event chain start with `hoi4-new-mod`. For a bug use `hoi4-investigate`.
- Look up script, documentation and vanilla through the `hoi4_agent_tools` server, never the web wiki. If it is missing, say so once and mark those checks as not run. If it answers `WORKSPACE_CONTEXT_NOT_FOUND` or `WORKSPACE_CONTEXT_REQUIRED`, it does not know this folder: follow "The tools cannot see this mod" in `mcp-usage.md` of `hoi4-project-rules`, and never pass another mod's `workspaceId`.
- Use the named `hoi4-*` agents for helpers. A helper knows only its brief: name the files, the skill to read and the check to run.
- Text, icons and script for one thing change together. Run `python -B .tools/check.py changed --paths <your files>` before you report.
- Look at the result as a player would before you call it done, and report every simplification, every check that did not run and, apart from your own, every error that was there before.
