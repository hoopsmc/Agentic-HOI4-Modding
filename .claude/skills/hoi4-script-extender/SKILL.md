---
name: hoi4-script-extender
description: Use for `hse_` names, `hse/insertions` files, or a wish normal script cannot do, such as map changes during play, through the HOI4 Script Extender.
---

# HOI4 Script Extender

The HOI4 Script Extender is a separate, experimental program for players on Windows. It gives a mod moments to react to, map changes during play and window changes that normal script does not have. HOI4 Agentic Setup puts it into the game folder (`winmm.dll` beside `hoi4.exe`). Never copy, build or replace that file yourself: send the user to Setup, **Update and repair**, **Add or remove parts**.

Version **0.2.0** runs on Windows x64 with HOI4 open beta **1.20.3.0.bb4c (9926)**. Other game builds leave it off. Version 0.1.1 targeted the same beta and 0.1.0 targeted 1.20.3.0.ffbb (02c5). Use the 0.2.0 installer to remove 0.2.0. Earlier installers do not recognize its DLL.

Multiplayer remains unverified. Everyone needs the same game, extender and mods. Shared games disable rules and on-actions. Startup triggers can still answer yes, which can suppress the fallback. See [multiplayer and visual mode](https://github.com/hoopsmc/hoi4-script-extender/blob/v0.2.0/docs/MULTIPLAYER.md).

## Decide once, with the user

Ask this in the first consultation of a feature that would use it, with the other open questions, and record the answer in `decisions.md`:

| Answer | What it means for the mod |
|---|---|
| Optional (suggest this) | Give each feature a normal script fallback for players on other platforms or builds and for players without the extender. Check the shared-game behavior separately. |
| Required | The mod says so in its description and shows one short event at the start when any `hse_feature_` trigger it needs is not true. `hse_present` alone is not enough: it stays yes when a single ability is off. |
| Not at all | Plain script only. Do not mention the extender in the mod. |

Reach for normal script first. Use the extender where the game has no effect, trigger or on action for the wish, and say in the plan which piece needs it. Never promise an ability that is not in the [ability list](references/abilities.md).

## How a mod talks to it

| The mod wants | It writes |
|---|---|
| To know whether an ability works | the trigger `hse_feature_<module>`, or `hse_present` for the extender itself |
| To react to a moment | an on action `hse_on_<moment>` in `common/on_actions/` |
| To change the map, a rule or the screen | a flag that begins with `hse_` |
| To change a window or text file of the game without replacing it | a file in `hse/insertions/`, see [insertions](references/insertions.md) |

Read the matching [ability row](references/abilities.md) for the name, scope, limits and evidence. Keep `hse_` for extender calls. Prefix your own flags, triggers and events with your mod's tag (here `vrn_`). Check the individual feature before promising a camera route, scene or cross-campaign memory. Those require optional builds.

### The trigger files

Each trigger the mod asks needs its own file in the mod, `common/scripted_triggers/<name>.txt`, with exactly this content (here for `hse_feature_battles`):

```
# Ship this file as it is. The game reads "no" here. While the extender works, it answers "yes" instead.
hse_feature_battles = {
	hidden_trigger = { always = no }
}
```

One trigger per file, the file named like the trigger, nothing else in it. Without the file the trigger is unknown to the game and the block that asks it breaks. Several mods may ship the same file.

Ship the mod as a folder, never as a zip. In a zipped mod every `hse_` trigger stays "no" while the moments still fire, so a guarded stand-in counts twice. Insertions do not load there either.

## Write it with a fallback

A change to the map, in an event, focus or decision:

```
if = {
	limit = { hse_feature_map = yes }
	64 = { set_state_flag = hse_closed }
}
else = {
	64 = { damage_building = { type = infrastructure damage = 3 } }
}
```

A moment, with a slower stand-in for players without the extender:

```
on_actions = {
	hse_on_battle_won = {
		effect = { add_to_variable = { vrn_victories = 1 } }
	}
	# Only with the user's permission for on_weekly
	on_weekly = {
		effect = {
			if = {
				limit = { NOT = { hse_feature_battles = yes } has_war = yes }
				add_to_variable = { vrn_victories = 0.25 }
			}
		}
	}
}
```

- The stand-in may not count twice. Guard it with `NOT = { hse_feature_... = yes }`, as above.
- A stand-in on `on_weekly`, `on_daily` or `on_monthly` needs the user's explicit permission, as everywhere in this project. Prefer an on action, event, focus or decision that the game already runs.
- The fallback is a real choice, not an empty `else`. Its tooltip describes what happens for this player, so use the same trigger in the localisation (scripted localisation or `custom_effect_tooltip` in both branches).
- Never build a victory path, a focus reward or the start of the mod's main mechanic on a moment alone.

## Rules that are easy to miss

- **Most flags take effect on the next game hour.** Some visual effects continue in real time during a pause, including a light pulse and the cursor beam.
- **Flags are saved.** Clear a flag when its reason ends. Clearing brings the old map back, it does not undo script effects, orders or captured land.
- **One request per place.** Two different terrain flags on one state, or on one province, cancel each other. Clear the old flag before you set the next.
- **"Time only" moments** do not fire for changes that script makes while the game is paused.
- **Ground colours** are cosmetic. Pulse overrides glow. Within a style the priority is red, green, gold, blue, violet, then white. Weather overlays leave the simulation unchanged.
- **A closed state** cannot be entered. Take divisions, supply hubs and capitals into account before you close it, and never close the last way out of a country without a reason in the design.
- **Heavy moments:** battles and trade fire often. Keep their effects short, with no loop over all countries.
- **Visual mode in 0.2.0.** An empty `hse-shared.txt` beside `hoi4.exe` leaves trigger files unchanged for the whole process. Only `interface`, `gfx` and `localisation` insertions apply. Set cosmetic flags on every computer outside feature checks. Restart to change modes. Versions 0.1.0 and 0.1.1 ignore the marker.

## Check it

1. Compare every `hse_` name with [abilities.md](references/abilities.md), letter by letter. A wrong name does nothing, mostly without a line in the log.
2. `hoi4.script_validate` reports `hse_` triggers as unresolved, because the game's documentation does not know them. That is expected for the exact names of the list and for nothing else.
3. The load rules accept an `hse_on_` moment as a start. They do not notice that a feature never starts for players without the extender. Check that by hand for every such moment.
4. Read both branches: with the extender, and without it.

## Test it in the game

Follow the recorded testing choice in `hoi4-live-playtest`. Check the feature and its fallback in separate starts. For the fallback in 0.2.0, an empty `hse-disabled.txt` beside `hoi4.exe` disables all modules, file changes and updates before startup. It takes precedence over `hse-shared.txt`. Check for a fresh `OFF: hse-disabled.txt` log entry. Preserve any pre-existing markers. For older releases use Setup's **Add or remove parts** and check the log date, since removing the DLL leaves the earlier log in place.

- Read `%LOCALAPPDATA%\hoi4-script-extender\hse.log` yourself after the start. `ON: game version ...` means that it works. `OFF: ...` gives the reason, usually another game build. `<module> stays off: ...` names one missing ability.
- For flags and moments let at least one hour pass, then look for the line of your ability, such as `map: state 64 is closed` or `hse_on_battle_won: [Country(..), ..]`.
- Insertions are logged when the game reads the file: `insertions: 2 pieces in ...\interface\alerts.gui`. `0 pieces`, `conflicts or finds no place`, `nothing to change` and `left out` mean that a change is missing.
- `<trigger>: expected a single fallback trigger` means that the trigger file is not exact.
- `SHARED GAME: rules are off` means the simulation features are inactive. Existing flags can still affect the picture.
- Report what you saw in this build. Test features marked experimental or tested only outside the game before relying on them.

## Hand over

Name in the mod's description what the extender adds, that it is optional or required, that it is for Windows, what holds in multiplayer (see the top of this page), and the address <https://github.com/hoopsmc/hoi4-script-extender>. In the feature's `docs/` file list the abilities it uses with their fallbacks.
