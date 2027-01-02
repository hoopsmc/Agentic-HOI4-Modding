---
name: hoi4-script-extender
description: Use when a design could gain from what normal HOI4 script cannot do, such as map changes, light, films or battle moments, and for every `hse_` name.
---

# HOI4 Script Extender

The HOI4 Script Extender is a program beside the game that gives a mod what the game's own script does not have. As a whole it covers:

| Area | What a mod gets |
|---|---|
| Moments | It learns when a province falls, a battle starts or ends, a focus, technology or building is done, a ship sinks, a decision is taken or the player clicks the map |
| The map | States close or open, terrain changes, borders shut or open, islands rise, places far apart get a way |
| Light and weather | Burned, frozen or dark ground, glowing borders, snow lines, coloured rivers, fog, real weather, a light around the pointer |
| Time | Game speed, pauses and the date belong to an event |
| Units | Organisation and strength in battles, parachute drops, marked divisions that can be held, figures beside them |
| The screen | Changes to windows of the game without replacing their files, hidden messages, pointers for lessons |
| Films and sound | Camera paths, scenes with captions and moving models, a shaking view, sounds at a place |
| Lua | Logic, map questions and a record of the player over all campaigns, in a real programming language: skill `hoi4-lua` |
| Errors | A list of the mod's faults inside the running game, and changed files without a restart |

Read the row of an ability before you use it: [moments, time, battles and windows](references/abilities-rules.md), [map, light, camera and sound](references/abilities-map.md), [insertions into windows](references/insertions.md).

It runs on Windows x64 with HOI4 open beta **1.20.3.0.bb4c (9926)**. This skill describes version **0.4.0**. Another game build leaves it off, and a feature that came later answers no on an older version. HOI4 Agentic Setup puts it into the game folder (`winmm.dll` beside `hoi4.exe`). Never copy, build or replace that file yourself: send the user to Setup, **Update and repair**, **Add or remove parts**.

## Think of it while you design

Ask of every mechanic, event and scene: what would the player see, feel or be able to do if normal script were not the limit? Then look for the ability. Three signs that you stopped too early:

- A text tells what the map could show: a land burns, freezes, goes dark, floods, closes.
- A daily or weekly check guesses at something the extender reports in the hour it happens, such as a won battle or a lost province.
- A modifier stands in for a thing with a place, such as a storm, a monster or a front.

An ability has to carry the mechanic: the player decides by it, or reads the world from it. An effect that only decorates wears off the third time.

| The job | Take |
|---|---|
| The game has an effect, trigger or on action for it, and the logic is a few lines | normal script |
| The game cannot do it, or cannot tell when it happens | an ability of the extender |
| Choosing the best of many, comparing, sorting, scoring, finding a road, several inputs in one number, a memory over campaigns | Lua (`hoi4-lua`) |
| All three | The extender reports the moment, Lua decides, script and extender flags carry it out |

Never promise an ability that is not in the lists. What they mark *code only* or *offline only* gets a test in the game before a design rests on it.

## Decide once, with the user

Ask in the first consultation of a mod or a big feature, with the other open questions, and record the answer in `decisions.md`. A mod that already answered keeps its answer.

| Answer | What it means |
|---|---|
| The full experience needs it (suggest this when the design gains from it) | Build the real thing on the extender. Without it a campaign still loads, runs and saves without errors, and one short message at the start says in plain words what is missing and where to get it. No second, weaker copy of each feature. |
| It is an extra | Every feature also works in normal script, and the extender makes it better. For a mod whose players are mostly on Linux or macOS. |
| Not at all | Plain script. Do not mention the extender in the mod. |

## How a mod talks to it

| The mod wants | It writes |
|---|---|
| To know whether an ability works | the trigger `hse_feature_<module>`, or `hse_present` for the extender itself |
| To react to a moment | an on action `hse_on_<moment>` in `common/on_actions/` |
| To change the map, a rule or the screen | a flag that begins with `hse_` |
| To change a window or text file without replacing it | a file in `hse/insertions/` |
| To run logic | `lua = "..."` and files in `common/lua/` |

Keep `hse_` for extender calls. Your own flags, triggers and events begin with your mod's tag (here `vrn_`).

### The trigger files

Each trigger the mod asks needs its own file, `common/scripted_triggers/<name>.txt`, with exactly this content:

```
# Ship this file as it is. The game reads "no" here. While the extender works, it answers "yes" instead.
hse_feature_battles = {
	hidden_trigger = { always = no }
}
```

One trigger per file, the file named like the trigger, nothing else in it. Without the file the trigger is unknown to the game and the block that asks it breaks. Several mods may ship the same file.

Ship the mod as a folder, never as a zip. In a zipped mod every `hse_` trigger stays "no" while the moments still fire, and insertions do not load.

### One request, one moment

```
# A decision closes the pass while the avalanche lasts.
complete_effect = {
	64 = { set_state_flag = hse_closed }
	hidden_effect = { country_event = { id = vrn_pass.2 days = 30 } }
}
# vrn_pass.2 opens it again.
immediate = { 64 = { clr_state_flag = hse_closed } }
```

```
on_actions = {
	hse_on_battle_won = {
		effect = {
			# ROOT the winner, FROM the first enemy, FROM.FROM the state
			if = {
				limit = { has_country_flag = vrn_blood_oath }
				add_to_variable = { vrn_oath_victories = 1 }
			}
		}
	}
}
```

## Without the extender

- **Ask where it matters.** A decision, focus or event that is nothing without the ability asks `hse_feature_<module> = yes` in `visible`, `available` or `trigger`. A player without it never sees a button that does nothing.
- **Say it once and honestly.** One event at the start of a campaign names what is missing and links <https://github.com/hoopsmc/hoi4-script-extender>. Ask the features the mod uses, not only `hse_present`: that one stays yes when a single ability is off.
- **Nothing gets stuck.** No focus that must be passed, no victory path and no running mission waits for a moment that never comes.
- **If the mod chose "extra"**, the stand-in may not count twice: guard it with `NOT = { hse_feature_... = yes }`. A stand-in on `on_weekly`, `on_daily` or `on_monthly` needs the user's permission. Its tooltip says what happens for this player.
- **Saves go both ways.** A flag stays in the save when the extender is removed and works again when it returns.

## Rules that are easy to miss

- **Most flags count after the next game hour**, lights under the pointer, clicks, sounds and Lua at once. Clear a flag when its reason ends. Clearing brings the old map back, it does not undo script effects, orders or captured land.
- **One request per place.** Two different terrain flags on one state or province cancel each other. Clear the old one first.
- **Some moments fire only while the clock runs**, and then not for what script changes in a pause.
- **Colours and weather pictures change nothing but the picture.** Only `hse_weather_temperature`, `_snow`, `_rain` and `_sky` change the real weather.
- **A closed state cannot be entered.** Think of divisions, supply hubs and capitals inside, and never close the last way out of a country without a reason in the design.
- **Battles and trade fire often.** Keep their effects short, with no loop over all countries.
- **Scenes**: every scene in `hse/scenes.txt` needs `return <milliseconds>` before its `end`. One faulty scene turns all of them off, and `hse.log` says `stays off`.

## Check it

1. Compare every `hse_` name with the lists, letter by letter. A wrong name does nothing, mostly without a line in the log.
2. `hoi4.script_validate` reports `hse_` names and `lua` as unresolved, because the game's documentation does not know them. That is expected for the exact names of the lists and for nothing else.
3. Every flag that is set has a place where it is cleared, also when the country is annexed or the event chain breaks off.
4. Read the mod once as a player without the extender: does it load clean, is something stuck, is the message true?

## Test it in the game

Follow the recorded testing choice in `hoi4-live-playtest`. Start the game with `-debug`: a small line at the lower left counts the mod's faults, Ctrl+Shift+E opens the list, and many changed files count without a restart.

- Read `%LOCALAPPDATA%\hoi4-script-extender\hse.log` yourself after the start. `ON: game version ...` means that it works. `OFF: ...` gives the reason, usually another game build. `<module> stays off: ...` names one missing ability.
- Let at least one hour pass, then look for the line of your ability, such as `map: state 64 is closed` or `hse_on_battle_won: [Country(..), ..]`, and look at the map.
- `insertions: 2 pieces in ...\interface\alerts.gui` means that a window was changed. `0 pieces`, `conflicts or finds no place`, `nothing to change` and `left out` mean that a change is missing.
- `<trigger>: expected a single fallback trigger` means that the trigger file is not exact.
- **Without the extender:** put an empty file `hse-disabled.txt` beside `hoi4.exe`, start again, look for a fresh `OFF: hse-disabled.txt` in the log, then remove your file. Leave markers alone that were there before.
- Report what you saw in this build, and name what nobody has seen yet.

## Hand over

The mod's description names what the extender adds, what is missing without it, that it is for Windows, and its address. In the feature's `docs/` file list the abilities it uses and what a player without them gets.
