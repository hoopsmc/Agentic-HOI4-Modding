---
name: hoi4-lua
description: Use for Lua in a HOI4 mod, and for logic that scores, sorts, compares, searches the map or remembers the player over campaigns.
---

# Lua in a HOI4 mod

The [HOI4 Script Extender](../hoi4-script-extender/SKILL.md) runs Lua 5.4 inside the game. One line in an effect or trigger calls a function of the mod, in that scope. Lua reads and sets the game's variables, runs every effect and trigger of the game or a mod, asks the map for neighbours and roads, and keeps a record of the player over all campaigns.

It needs extender **0.4.0** or newer on Windows x64, game build 1.20.3.0.bb4c (9926). Calling script, tooltips, map questions and the player's record were seen in the game. **Known fault in 0.4.0: Lua does not find the controls of a window.** Use a scripted GUI for now. The repair is planned for 0.4.1.

Read [every call](references/calls.md) before you write, and start from a [worked example](references/examples.md).

## Lua or script

Use Lua as soon as one of these is true. Logic belongs to it, not only the hard cases.

| The job | Why Lua |
|---|---|
| Pick the best of many: a target, a hero, a successor, a state | A score for each and one comparison, where script needs arrays and temporary variables |
| Sort, rank, take the first three | `table.sort` |
| A number that depends on several things | One formula that can be read and tuned |
| A road, a spread, land cut in two | `hoi4.path`, `hoi4.regions`, `hoi4.neighbours` |
| A plan of a computer opponent | Weigh all options at once and keep the reason |
| The same block for 20 countries, states or items | A table and a loop instead of copied script |
| Achievements, secrets or an answer that a later campaign remembers | `hoi4.record` |

Stay in script for what script is made for:

- One condition or a fixed reward. `add_political_power = 50` needs no Lua.
- What the game's own AI, tooltips or editors must read: `ai_will_do`, `modifier` blocks, costs, focus prerequisites.
- Definitions: focuses, ideas, decisions, events and units are script files. Lua is called from them.
- `history/`. Lua does nothing there. Use `on_startup`.

Nobody has measured that Lua is faster than the same logic in script. Choose it for what it can express. Say a speed only after you measured it.

## Files

1. `common/scripted_triggers/hse_feature_lua.txt`, for map questions also `hse_feature_lua_map.txt`, for the player's record `hse_feature_record.txt`. Each holds only its own stub:

```
hse_feature_lua = {
	hidden_trigger = { always = no }
}
```

2. `common/lua/vrn_<topic>.lua`. All files of all mods share one space, and a file with the same name as another mod's replaces it. So the file and the one table in it carry your mod's tag:

```lua
vrn = vrn or {}

local WAR = 0.5  -- a number of taste stands here, with its meaning

function vrn.council()
    local power = 20 + hoi4.get("num_of_factories") / 2
    if hoi4.trigger.has_war(true) then power = power * WAR end
    hoi4.effect.add_political_power(math.floor(power))
end
```

Write `vrn = vrn or {}` in each file, so that their order does not matter. Everything else is `local`.

## The bridge

**Script calls Lua.** The scope is the one where the line stands, ROOT, FROM and PREV included.

| Script | Does |
|---|---|
| `complete_effect = { lua = "vrn.council" }` | Calls the function |
| `available = { lua = "vrn.may_meet" }` | The function returns `true` or `false`. `nil` is no |
| `lua = "vrn.pay(5)"`, `lua = "hoi4.get('x') > 5"` | Runs the text, single quotes inside |
| `log = "lua: vrn.council"` | The same in an effect. Without the extender it is an ordinary log line |

**Lua calls script.** `hoi4.effect.<name>(value)` and `hoi4.trigger.<name>(value)` take any effect or trigger, also the mod's own. A table becomes a block: `hoi4.effect.country_event { id = "vrn.4", days = 2 }`. Put a longer piece into a scripted effect and call that.

**Data goes through variables and flags, in both directions.** Lua remembers nothing between two calls, and a changed `local` at the top of a file is set back. What must last is a variable or flag, and the save keeps it. A country or state is stored as a name: `hoi4.set("vrn_target", "FRA")`, shown with `[?vrn_target.GetName]`.

**Who does what.** Lua chooses, script carries out. A function writes its choice and a reason number into variables. Script checks that the choice is allowed and runs it. The reason number becomes one plain sentence for the player. So a tester can see why, and an error in Lua harms nothing.

## When it fails or is missing

- **No extender.** The game does not know the word `lua` and writes one line about it into `error.log`. Use the `log = "lua: ..."` form in effects to stay clean. Keep the call behind `hse_feature_lua = yes`, and hide or explain what is missing, as the mod decided (`hoi4-script-extender`, "Without the extender").
- **An error in Lua.** It ends that call. What was changed before stays, a trigger says no, and an `else` of the script never sees it. Where the result must not be missing, let the script ask for an answer:

```
vrn_choose_target = {
	set_variable = { vrn_no_answer = 1 }
	if = {
		limit = { hse_feature_lua = yes }
		log = "lua: vrn.target"      # sets vrn_no_answer to 0 once it has decided
	}
	if = {
		limit = { check_variable = { vrn_no_answer = 1 } }
		vrn_target_simple = yes      # one plain choice, so that the chain goes on
	}
}
```

Call this from `immediate`, an on action or a `hidden_effect`, not from a block that writes a tooltip.

## Tooltips

- **An effect writes its own.** When the player points at the button, the extender runs the function without changing anything and shows the game's line for each effect. It ends at `hoi4.random`, a `random_` scope or a variable just set to a name, and shows only what is certain.
- **A trigger with one game condition** shows that line. For numbers or several conditions call `hoi4.tooltip("vrn_key_tt")` first, otherwise the player sees no reason.
- `hoi4.tooltip` in an effect replaces the automatic lines. Use it for a surprise, or for a function that only sets variables.

## Windows

**Known fault in 0.4.0: Lua does not find the controls of a window.** Use a scripted GUI for now. The repair is planned for 0.4.1. The form below is what the calls are made for. Do not ship a window that depends on it.

Register at the top level of a `common/lua` file, with the names from the `.gui` file. Handlers run in the player's country, also in a pause.

```lua
local WINDOW = "vrn_council_window"
local function refresh()
    hoi4.element(WINDOW, "vrn_debt"):set_text("vrn_debt_line")
    hoi4.element(WINDOW, "vrn_pay"):set_enabled(hoi4.get("vrn_debt") > 0)
end
hoi4.on_open(WINDOW, refresh)
hoi4.element(WINDOW, "vrn_pay"):on("click", function()
    hoi4.effect.vrn_pay_debt(true)
    refresh()
end)
```

- The window itself, its art and its controls stay in `.gui` and `.gfx` (`hoi4-scripted-gui`, windows of the game through `hse/insertions`). Lua gives them behaviour.
- Looks last until the window closes. Keep the state in variables and draw it again in `on_open`.
- Text for the player comes from localisation keys, never from a Lua string.
- List rows and map icons cannot be reached. A call to a missing control returns `false`.

## Speed

- A call has one million steps, then it ends with an error. Steps are counted, not time.
- Ask the game once and keep the answer in a `local`. `hoi4.get`, `hoi4.trigger` and `hoi4.each` are the dear part, arithmetic is cheap.
- Put the limit into `hoi4.each(kind, limit, act)` instead of testing inside. `return true` stops early.
- Call it when something happens: a decision, an event, an `hse_on_` moment. No daily loop over all countries. A plan of an opponent once a week or month is enough. Regular pulses need the user's permission, as in script.
- A trigger in `visible` or `available` is asked very often while the list is open. Keep it to a few reads, or let an effect store the answer in a variable.

## Rules

- **A trigger only looks.** `hoi4.set`, `hoi4.effect` and `hoi4.random` are errors there.
- **The same input gives the same choice.** Ties go to the lower number. Chance comes from `hoi4.random`, the game's own dice.
- **Numbers have five digits after the point** once they are in a variable. Round before you store.
- **Missing on purpose:** files, network, `require`, `load`, `debug`, `math.random`, `math.sin`, `math.exp`, `math.log`.
- `hoi4.effect("...")` with pasted text is the last resort. It hides mistakes from every check.
- A being or country in the story knows only what it could know. Do not let an opponent read the player's secrets only because Lua can.

## Find a mistake

1. `%LOCALAPPDATA%\hoi4-script-extender\hse.log` names file, line and reason: `lua: common/lua/vrn_council.lua:31: attempt to compare nil with number`. A mistake in script that Lua hands over also stands in `error.log`.
2. Start the game with `-debug`. The list (Ctrl+Shift+E) shows Lua errors too. A saved `.lua` file counts at the next call, about a second later. A file that cannot be read leaves the version before in use.
3. `hoi4.log("vrn target", best, most)` writes your own line into `hse.log`. In the console, `effect lua = "vrn.council"` runs a function at once.
4. Typing errors are found without the game: `luac -p common/lua/*.lua` when Lua 5.4 is installed, or `cargo run --features lua --example lua_try -- <mod>/common/lua` in a checkout of the extender.
5. `hoi4.script_validate` does not know `lua` and reports it as unresolved. It does not read `.lua` files.

Done means: you saw the choice, its tooltip and its reason in the game, once with each important input, and the log has no `lua:` error. What nobody has seen you name.
