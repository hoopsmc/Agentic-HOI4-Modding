# The living game design document

Part of the [hoi4-new-mod](../SKILL.md) skill. Read before drafting `docs/mod/brief.md`.

Write the game design document (GDD) in the mod before specifying or implementing features. Open with a short creative brief a new collaborator can read in one sitting. Then explain how a campaign works through concrete decisions. Keep it as short as the game allows.

## One home

- **New mod.** After choosing the direction, write `docs/mod/brief.md` using the structure below. The planning command starts the round. The agent writes the document. For newly started whole mods, the planner checks for a design after the vision. If the design already exists, put a single Markdown link to it in the brief, using a path relative to the brief or its full web address. Open the target and verify its content during review, including external links. Older ledgers keep their existing checks. Resolve suggestions in the existing consultation before building.
- **Existing mod.** Follow project instructions and links first. Extend an existing brief in place. If another document already governs design, link to it from `docs/mod/brief.md` and edit the original. Preserve local sections, prior answers, IDs and history. If neither exists, reconstruct the relevant campaign from current scripts, localisation, art, play evidence and agreed decisions. Distinguish observed rules from inferred intent.
- **Expansion.** Read the current design before starting the addition. Trace changed inputs and outcomes in both directions. Revise the affected sections, including what returning players keep, and link the request brief. Label the intended edition so readers can still identify the released rules. When archiving a completed ledger, refresh links to moved planning files using the directory printed by `gate --archive`. Qualify reused pillar IDs by round.
- **Small edits.** A spelling fix needs no design exercise. If a balance change alters a promised choice, revise that passage and its checks. Follow the normal ledger rules.

Use the vision for pillars, decisions for answers and their origins, canon for lore status and the ledger for work and proof. Link to them. Keep precise implementation rules in the accepted feature spec and current values in their controlling data. Resolve contradictions using the latest authorized decision and canon policy. Record unresolved questions where they arose and continue unaffected work.

## Drafting from a short request

1. Take every fact the request states as established (origin `user`).
2. Use prior answers and established facts next. For each remaining gap, write a suggested answer that fits the request and the game, with a one-line reason. Mark it `(suggested)`.
3. Prefer suggestions that keep the mod playable and coherent at every phase: a start date with a vanilla bookmark, nations the map can hold, a tone the art route can reach.
4. Never invent real people's words or attribute views to them. Real history, people and places follow the canon policy.

## Template

Use these headings where they fit. Replace prompts with decisions and examples. Explain any relevant vanilla behavior you retain.

```markdown
# <Mod name>: game design

Pitch: <who plays, what they want and what makes it hard>
Edition: <design target and link to current release>
Status: draft | agreed (date)

## Setting
- Premise: <one or two sentences: what is different about this world>
- Era and start date: <for example 1936.1.1, the vanilla bookmark it uses or replaces>
- Map concept: <where it sits on the map: existing states, a new island or region on the vanilla map, or a new world>
- Kind of mod: <add-on to the vanilla world | total conversion>
- Compatibility: <vanilla compatible | needs listed DLC | standalone>; <other mods it must load with, if any>

## Nations
| Tag | Name | Role | Playable | Notes |
| --- | --- | --- | --- | --- |
| <TAG> | <name> | <protagonist, rival, faction leader, minor> | yes/no | <ideology, government, key characters> |

## Tone and themes
- Tone: <for example grounded alternate history, pulp adventure, grim, satirical>
- Themes: <three to five>
- Limits: <subjects to avoid or treat with care>

## Visual and audio style
- Art direction: <period, palette, references: for example "1930s Mediterranean poster art, sea greens and bronze">
- Portraits, flags, icons: <generated in the mod's style | vanilla reuse | sourced>
- Music and sound: <none | vanilla | sourced or licensed>

## Playing a campaign
- Promise and boundaries: <link the pillars and canon, what lore permits, what play can change, what stays fixed>
- Opening: <first goal, visible cue, alternatives, opportunity cost and immediate feedback>
- Repeat: <what the player reads, spends or risks, what changes and how it shapes the next choice>
- Pace: <when pressure rises, how the middle differs from the opening, how late play resolves it>
- Outcomes: <success, setback, recovery, defeat and any vanilla end conditions>
- Replay: <a different viable route and why another run rewards it>

## Connected systems
For each important interaction, give it a stable heading.
- Flow: <source of scarce resource, limits, competing uses, timing, effect on another system and return effect>
- Opposition: <AI goals, cues, responses, constraints and fallback when blocked>
- Experience: <where to act, what the UI previews, how text, image and sound signal results, how to learn and retry>
- Check: <starting situation, contrasting actions and observable results, including failure, AI and save/reload>
- Links: <relevant pillar and decisions, feature spec, ledger row and player guide subject>

## Build plan
- Aim: <the complete mod this idea implies, in one or two sentences>
- Core (playable first): <the country, its map presence, a focus tree, the first events, its characters and art>
- Expansion 1: <for example the rivals and their trees, an event chain, a decision category>
- Expansion 2 and later: <each a playable step towards the complete mod>
- Surfaces: <every surface the plan touches: map, country, history, ideas, characters, focus_tree, events, decisions, mechanics, interface, ai, art, localisation>
- Excluded by the user: <only what the user chose to leave out, with the decision id>

## Autonomy
- Level: <checkpoints | interactive | autonomous>, from <the user's words | their standing preference | the default>
- In-game testing: <the answer recorded in decisions.md>
```

## From design to release

1. Give each builder the section and its pillar. Derive a playable phase and dependent ledger rows from it. In the feature spec name the row, prerequisites, triggers, effects, timing, exceptions, AI, localisation and assets. Check feasibility with the installed documentation and vanilla examples. Mark uncertain behavior and test it before relying on it.
2. Write acceptance as a starting position, an action and a result the player can recognize. Include a competing choice and a recovery path. Build from the spec. Record checks, renders and actual play results separately in the ledger. Track the tested build and save. Leave unobserved outcomes explicit.
3. At review, compare the result with the intended decision. Fix implementation drift at its source. If play exposes a weak design, apply agreed changes to the GDD and spec, follow the ledger amendment rules and retest affected paths. Keep older evidence tied to its edition.
4. Update the [player wiki](../../hoi4-mod-wiki/SKILL.md) with the feature. At release compare the home diagram, articles, examples, lesson and images against the build. Link the edition and changes in the existing release notes. Keep future or restricted material out of public views.

## Worked example: The Last Ferry

**Pitch.** In January 1936 the fictional Orra Strait has one working ferry. As the island council, keep the garrison supplied through three winter crossings without starving the town. The storm closes the port in April whatever the player does. Canon fixes the storm. The council decides who waits.

**First edition, winter crossings.** The player opens the Decisions panel each month. A quay icon and a dated warning show the next sailing. Each sailing offers two holds. A food crate prevents a month of shortages. A fuel crate keeps the coastal patrol running and protects the next cargo. An extra food crate builds a reserve for a missed delivery. An idle patrol costs one hold next month. Spend a reserve or accept a shortage to restart it. The AI protects the patrol while food remains and feeds the town first after a shortage.

Two consecutive shortages end the council's mandate. Survive March with the patrol active to secure the strait. Otherwise the port closes under military control. The wider war continues under vanilla rules. A cautious player can split every sailing. A third cargo, machine parts, opens a coastal workshop for the rest of the war if delivered by February. Stockpiling food in January lets the player ship parts in February while eating from reserves, then accept one shortage to ship fuel in March.

**Feature handoff.** Pillar `V-1` gives each cargo a visible cost next month. Ledger row `winter-cargo` links this section to the cargo spec. On a January departure with no reserve, choosing two food crates stores one and idles the patrol. February offers one hold. Spending the reserve and shipping fuel restores two holds in March. Splitting January cargo instead leaves two in February and no reserve. The first lesson previews both manifests, then points to the reserve action after a missed patrol. Use a striped crate and a written count so color alone carries no rule.

**Proof to collect.** Check the once-per-month restriction and translated labels. Compare both routes in game, reload before February and verify that no extra sailing appears. Observe the AI after a shortage. Attach the matching save, result and panel image to the row. The `winter-crossings` article defines patrol capacity and illustrates the lost hold. The tutorial entry describes the starting balance, required action and completion condition. Test the separate interactive lesson in the mod. These are expected results for a proposed mod.

**Expansion, icebreakers.** The request adds an icebreaker for February alone. Amend the same winter crossings section for the new edition. A running patrol can escort it once, opening a third hold now but leaving only one hold in March. The patrol needs fresh fuel in March to return to duty. Keep January and the mandate rules intact. Existing saves without an escort record start with the offer unused. The AI takes the escort if the workshop is still closed and the town can eat this month. It risks one shortage in March to restore the patrol.

Row `icebreaker-escort` cites the released cargo spec as its baseline. Keep ledger dependencies within the current round. Specify eligibility, expiry, AI refusal and save behavior. Test the offer with and without patrols, compare March capacity, reload after use and rerun the original split route without escort. Revise the lesson, home diagram and capacity example at the same article address. Replace the two-hold screenshot for the new edition and explain the temporary third hold in the release notes.

## The build plan

A short request always aims at the complete mod the idea implies. There is no size to pick and nothing is cut: the plan only sets the order. The core comes first and is playable on its own: the main country with its history, its presence on the map, a focus tree with real effects, its first events, characters and the art for all of it. Each expansion then adds the next part (rivals and their trees, longer event chains, decisions and mechanics, interface, AI for every new country, more art), and the mod is playable after each one.

Every phase is built to the full quality bar of its owning skills. The plan becomes the ledger's `scope.phases`, and each feature names its phase, so the gate builds the core before any expansion. Removing an expansion, or a part of one, needs the user's approval in `decisions.md`.

## Autonomy

The level (checkpoints, interactive or autonomous) is in `planning-round.md`: it decides who picks the direction, which questions you ask and when the user looks at a finished phase. `python -B .tools/check.py plan --level` prints the level in force; write it in the brief's `Autonomy` section.

The ledger's first art feature is a style round: you pick the style from the chosen direction and the user's stated preferences, record it under `## Decided alone`, and then each feature makes its own art. At the default checkpoints level the user sees it at the `playable` checkpoint, at the autonomous level in the report. Only at the interactive level is it shown for a reply before the rest is made.
