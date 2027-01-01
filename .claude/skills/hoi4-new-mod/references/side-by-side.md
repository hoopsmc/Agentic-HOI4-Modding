# Building the agreed plan side by side

Part of the [hoi4-new-mod](../SKILL.md) skill. Read once the ledger is agreed and before the first feature is built.

A ledger is not worked off in a row. You make what everything stands on alone, then every feature that needs nothing unfinished goes out at the same time, each to its own `hoi4-feature-builder`. The user does not have to watch: each part is clear, checked and yours to join.

## 1. The common base, by you alone

In a live build the order of "Together, live" in [how-thorough.md](how-thorough.md) counts instead: a helper makes the map while you build. For every other mod nothing else starts before this is done:

1. The map: land, states, provinces and cities. Map tools change shared files and need much memory, so one map call runs at a time and nothing runs beside it.
2. The country tag, colours, name list, history file and party names, so that the country loads.
3. The art style: one flag, one portrait, one icon.
4. `docs/mod/common-base.md`, the names every part uses before the other parts exist: file name per feature, id range or prefix for focuses, events, decisions, ideas and characters, every flag and variable with its meaning and who sets it, sprite names, state and province ids, writing style in three lines. A part that needs an event of another part takes its id from here.

Pictures can start as soon as the style is agreed: one process makes them beside the build, from the list of sprite names. Never start a second picture process.

## 2. Hand out everything that can start

`python -B .tools/check.py gate --next` lists every feature that can start now. Start a builder for each of them in one message, as many as the client runs at once, and the next one when a builder returns. Do not wait for a whole group.

**Many pieces of one kind: one first, then the rest.** For ten events, six bosses or a set of windows, finish a single one completely before the others start: built, checked, looked at in its render (and in the game when the in-game answer allows it), and worth playing by [player enjoyment](../../hoi4-feature-planning/SKILL.md#player-enjoyment). Repair it until it is good, and write down what it taught (section 4). Then hand out all the others at once, each brief with that piece as the example and with what must differ, so that the set does not become one piece with changed names. A fault in the first costs one repair, the same fault in all of them costs ten. Each of the others is then judged like the first: replace the dullest before you report, do not list it as a weakness. Features of different kinds do not wait for this.

Give each builder a brief that stands alone:

- the affected `hoi4-mod-wiki` articles, sources and illustrations to edit or a reason for no impact. Give one builder each shared page and merge dependencies before the release review
- the ledger row with its acceptance lines, and the path of `common-base.md`, the relevant GDD section, the canon and the feature's spec
- for gameplay, the player's cue, choice, reason to take part and visible result, with the prototype or example to try
- the files it owns (`owns` in the row). Nobody else writes them, and it writes nothing else
- the ids, flags, variables and sprites it may use and those it must create
- what it takes from other parts, by name, also when they do not exist yet
- the owning skill to read, and the one check it runs before it reports: `python -B .tools/check.py quick --paths <its files>`

Two features never own the same file. Split a large file into one per feature: the game reads every file in a folder. For a file that cannot be split (one focus tree, a shared `.gfx`, `on_actions`), the builders return their block, and you join the blocks.

A large focus tree is one feature per branch, with the positions of each branch fixed in the base, or one builder for the skeleton and then one per branch for effects and texts.

## 3. What each row of the very thorough package needs first

| Can start right after the base | Needs first |
| --- | --- |
| `history`, `politics`, `focus-tree`, `mechanic`, `events`, `decisions`, `manpower`, `equipment`, `characters`, `ideas`, `world` | only the base |
| `forces`, `companies` | the names of the own equipment, from the base or from `equipment` |
| `ai`, `achievements` | the finished `focus-tree`, `decisions` and `mechanic` |
| `sound-text` | each builder writes the texts of its own part. The last pass over all texts comes when the parts are joined |
| `units-3d` | `equipment` and `forces` |

A feature of a later phase may start early when nothing it needs is missing. Set its `passes` only after the earlier phase has passed, because the user gets the phases in order.

## 4. Join, check once, review once

- Join shared files yourself, then run the slow checks once for the whole group of finished parts: `check.py quick`, the script validation, renders, `hoi4.mod_health`. They are the real queue. A run per part costs more time than the building.
- Start the specialist audits of the group at the same time, one per part (in a live build not here: they run once, at the end). A second audit of a part only when the first found a serious fault.
- Include [player enjoyment](../../hoi4-feature-planning/SKILL.md#player-enjoyment) in the group's existing `hoi4_feature_completion_auditor` review. Compare the intended choice with what the player can actually do and see. Apply the same review yourself in a solo client.
- Return the specific obstacle and its cause to the responsible builder or designer. Fix a one-line fault yourself. Recheck the affected path after repair.
- Set `passes` with the evidence, commit each feature on its own, and go on until the ledger is done.
- Before the next piece of the same kind, put what this one taught into the mod's own skill and name that skill in the next brief (`hoi4-project-rules`, `skill-maintenance.md`, A finished piece teaches the next one).
- Clean up what the group left behind (`completion-proof.md`, Leave the mod clean).

## 5. One chat leads the mod

- The chat that builds the ledger leads: it alone writes the common base and the shared files, joins the parts and sets `passes`. More hands are helpers of this chat, not more chats.
- A second chat takes only a request that shares no file with a running part. It looks at `git status` and the ledger first, leaves changed files it did not make alone, and commits only its own paths (`hoi4-shared-git-commit`).
- Keep builders in the mod's folder. A Git worktree of an installed mod has no `.tools/`, because Git leaves that folder out, so neither the hooks nor the checks run there.
- When a long chat gets slow or forgets, hand over instead of pushing on: commit what is finished, append to `progress.md` what is done, what is half done in which files and what comes next, and wait for the helpers that still run. A new chat in the same folder reads that by itself and continues with `python -B .tools/check.py gate --take-over`.

Without subagents in the client, build the features one after the other in the order `gate --next` gives.
