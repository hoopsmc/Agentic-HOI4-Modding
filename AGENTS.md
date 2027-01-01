# Contributing to the HOI4 modding kit
Mod authors install this kit to give coding agents game knowledge, specialist roles, scripts, checks and an offline wiki.
This checkout builds the kit. Use a disposable mod for installation tests.

## Start here
- Read `README.md` for installation, `CHANGELOG.md` for shipped changes and open issues and pull requests for work in progress.
- Use Python 3.13 and the exact dependency versions in `RELEASING.md`.
- Edit skills in `.claude/skills/` and roles in `.claude/agents/`. Codex roles are generated in `.codex/agents/`.
- For Codex skills in this checkout run `python .tools/sync/sync_skills.py --target agents --mode link`.
- Edit `CLAUDE_template.md` for installed instructions. The root AGENTS guide is for kit contributors only.

## Run and test
- Run `python .tools/sync/generators.py` from the root after changing canonical sources.
- Check drift with `python .tools/sync/generators.py --check`.
- Run `python scripts/test_agent_sync_contract.py` and `python -m unittest discover -s scripts -p "test_*.py"`.
- Follow the component tests and clean installation checks in `RELEASING.md`. A clean source check cannot verify a Blender or game session.

## Release
- Check the published package pins and their integrity before choosing the source revision.
- Generate manifest evidence against that committed revision, then verify the manifest as described in `RELEASING.md`.
- Tag the manifest commit and attach the tracked archive as Agentic-HOI4-Modding.zip to its GitHub release.
- Check hidden runtime folders and a manual install from that ZIP. Keep credentials and local outputs out of archives.
- Check third-party media and wiki permissions separately from the code license.
