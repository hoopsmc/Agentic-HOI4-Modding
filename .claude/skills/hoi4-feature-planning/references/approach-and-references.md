# HOI4 Feature Planning: Question the approach, start from real examples

Part of the [hoi4-feature-planning](../SKILL.md) skill. Read it once for every larger plan, before the design is fixed and before work is split. It takes minutes. Small fixes and routine content do not need it.

It questions the way, never the goal. It never makes the wish smaller, simpler or later.

## 1. What the plan rests on

Write three lines each for the way the user named and for the way you would take yourself:

- **It rests on:** the one assumption that carries it, and its evidence: seen in the game, tried once, read in the documentation, or only believed. Add the game version.
- **It fails if:** the cheapest fact that would prove it wrong. When finding out takes minutes, find out now.
- **Instead:** one really different way to the same goal and what it stands on: a vanilla file, a mod, a measurement, an ability of the extender. Another name, number or colour for the same mechanic is not a different way. "None found" names the two places you looked.

Put the risky assumption first in the order of work: a small try in the game before ten files depend on it.

## 2. Limits nobody tried

"HOI4 cannot do that" is an assumption too, also when it stands in the mod's own notes. Without a try, a date and a game version it counts as open. Look in this order:

1. The installed documentation, the vanilla files and the game's plain-text define and shader files, through the reference tools. Vanilla often does it somewhere unexpected: another DLC's window, a raid, a special project, a scripted GUI.
2. `hoi4-script-extender`: real map changes, moments in battles, rules, time, camera and windows that script does not reach. Read the ability lists, not only their headings.
3. `hoi4-lua`: logic that looks at many countries or states, compares, plans or finds a road.
4. A small try in a test copy of the mod, when reading leaves it open.

Say what you found in one line: possible with what, or not found, where you looked and with which version. If the mod runs without the extender by decision, stay inside script and still name what the extender would add, once.

## 3. Different ways before one is chosen

For the central mechanic of a feature sketch at least three ways that differ in what the player does, not in theme or numbers. Examples of a real difference: hold a place, hunt something that moves, pay for time, trade with the threat, let it happen and use what it leaves.

- One of them starts from an ability of the game or the extender that the mod has not used yet.
- For each: what the player sees, what they decide, what stays afterwards, what it rests on.
- Choose one and say why in a sentence. The others stay as one line each under "Ways not taken" in the plan.
- An alternative goes to the user only when it beats their way by something they can judge. Then it is one question with your recommendation. Otherwise build their way.

## 4. References that were opened

A plan that says "like other games do it" has no reference. Before you design, open real examples and look at them: vanilla files, the reference mods the project allows, other games' mechanics, photographs, maps, historical sources.

| Example | Opened where | What it gives this design | What we leave out |
|---|---|---|---|

- Two to five examples are enough. At least one comes from outside HOI4 when the mechanic is new to the mod.
- Name only what you opened in this work, with file and line or the address. What you only remember is marked "from memory" and carries no decision.
- "What it gives" is concrete: a rule, a rhythm, a layout, a cost curve, a mistake to avoid. "Inspiration" is not an answer.
- Take the working principle, not the content. Respect licences, and never copy text or art.

## What goes into the plan

Three short blocks: what it rests on, ways not taken, references. They go to the builder with the plan, so that the next person does not repeat the search, and to the reviewer, who checks them. The reviewer also looks at the finished piece: where does each example show in it? One that shows nowhere was decoration and leaves the table.
