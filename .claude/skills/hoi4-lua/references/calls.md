# Lua: every call

Part of the [hoi4-lua](../SKILL.md) skill, for extender 0.4.0. Source: the extender's own [Lua guide](https://github.com/hoopsmc/hoi4-script-extender/blob/v0.4.0/docs/LUA.md).

## Values, scopes, effects

| Call | Takes | Returns |
|---|---|---|
| `hoi4.get(name)` | What `set_variable` accepts as a value: `x`, `FROM.x`, `global.x`, `GER.stability`, `num_of_factories`, `building_level@arms_factory`, `list^0` | A number, 0 when nothing is stored |
| `hoi4.get(name, default)`, `hoi4.has(name)` | The name of a variable | The default when nothing is stored, `true` when something is |
| `hoi4.set(name, value)` | A number, or a name as text: `"THIS"`, `"GER"`, `"FROM.x"` | |
| `hoi4.country(name)` | `"THIS"`, `"ROOT"`, `"FROM"`, `"PREV"` or a variable | A tag such as `"GER"`, or `nil` |
| `hoi4.state(name)` | The same | A state ID, or `nil` |
| `hoi4.numbers(array)`, `hoi4.countries(array)`, `hoi4.states(array)` | The name of an array | A list |
| `hoi4.effect.<name>(value)` | Any effect, also a scripted effect of a mod: `hoi4.effect.vrn_pay(true)`. A table becomes a block | |
| `hoi4.trigger.<name>(value)` | Any trigger | `true` or `false` |
| `hoi4.effect("text")`, `hoi4.trigger("text")` | Plain script | As above |
| `hoi4.scope(who, act)` | A tag, a state ID, `"capital_scope"`, `"var:x"`, `"FROM"`, and a function | What the function returns, `nil` when the scope does not exist |
| `hoi4.each(kind, limit, act)` | `"owned_state"`, `"neighbor_country"`, `"country"`: what follows `every_` and `any_`. The limit is script and can be left out | Runs the function in each. `return true` stops |
| `hoi4.random(n)` | A whole number, or nothing | 1 to `n`, or 0 up to 1, from the game's own dice |
| `hoi4.date()` | | A table with `year`, and `days` as a running count |
| `hoi4.tooltip(key)` | A localisation key | Nothing. Outside of a tooltip it does nothing |
| `hoi4.log(...)` | Anything | A line in `hse.log` |

Nobody has tried whether Lua sees a temporary variable of the script around it. Hand values over in the call (`lua = "vrn.rate(3)"`) or in a normal variable, and clear that afterwards.

- `hoi4.trigger.has_war(true)` is `has_war = yes`, `false` is `no`.
- A block: `hoi4.effect.set_country_flag { flag = "vrn_asked", value = 2, days = 30 }`.
- Inside `hoi4.scope` and `hoi4.each` the calls read and change the inner scope, and `PREV` is the one outside, as in script.
- `pairs` goes through numbers first, then texts in order, so a loop runs the same way on every computer.

## The map

Ship the stub `hse_feature_lua_map.txt` and ask `hse_feature_lua_map = yes`.

| Call | Answer |
|---|---|
| `hoi4.neighbours(state)` | The state IDs beside it, in increasing order. `true` as second argument adds impassable borders and states. An unknown state gives an empty list |
| `hoi4.distance(a, b)` | The game's distance between two states, or `nil` |
| `hoi4.path(from, to, cost)` | The cheapest road with both ends, or `nil`. `cost(state)` returns a number of zero or more for entering a state, or `nil` for no way through. Without it each step costs 1. The start costs nothing |
| `hoi4.regions(list)` | The connected parts of these states, the biggest first |

A road follows the map alone. Military access, supply or an enemy on the way count only when your `cost` says so. The borders are read once in each call of your function, so ask several things in one call.

## The player's record

`local record = hoi4.record("vrn")` keeps marks and numbers outside the save, for all later campaigns. Ship the stub `hse_feature_record.txt` and ask `hse_feature_record = yes`. Seen in the game. The script of every country writes into the same record, so ask `is_ai = no` first.

| Call | Result |
|---|---|
| `record:mark("deed_harbour")` | The entry is there from now on, with 1. A number that is there stays |
| `record:set(name, 5)`, `record:add(name, 1)`, `record:raise(name, 5)` | Sets it, adds to it, only raises it |
| `record:clear(name)` | Removes it |
| `record:has(name)`, `record:get(name, default)` | Yes or no, the number |
| `record:count("deed_")` | How many entries begin so |

Names take a to z, 0 to 9 and `_`, up to 64. Begin the record's name with your mod's tag: two mods with the same name share it. Prefer `mark` and `raise` for deeds, because a loaded save takes nothing away and `add` would count twice. Triggers and tooltips never write.

## Windows

Ship the stub `hse_feature_lua_windows.txt` and ask `hse_feature_lua_windows = yes`. **Known fault in 0.4.0: Lua does not find the controls of a window.** Use a scripted GUI for now. The repair is planned for 0.4.1.

| Call | Result |
|---|---|
| `hoi4.on_open(window, act)` | Runs each time the window opens or is rebuilt |
| `hoi4.is_open(window)` | Is the window visible? |
| `hoi4.hotkey("ctrl+shift+m", act, {window = window})` | A key, with the third argument only while that window is open. Not while the player types text. Take a free combination |
| `hoi4.element(window, name)` | The handle of a control. Names come from the `.gui` file |
| `element:on(event, act, options)` | `click`, `right_click`, `hover`, `leave` or `wheel`. `{replace = true}` takes the click away from the game |
| `element:exists()` | Is the control there, even hidden? |
| `element:set_text(text)` | A localisation key or plain text, on an instant text box |
| `element:set_picture(sprite, frame)`, `element:set_frame(n)` | On a standard button or icon. Frames start at 1 |
| `element:set_visible(bool)`, `element:set_enabled(bool)` | Show or hide, allow or grey out |
| `element:position()`, `element:set_position(x, y)`, `element:move(x, y, seconds)` | Read, place, or glide in real seconds, also in a pause |
| `element:size()`, `element:set_size(w, h)` | The size of the control. The picture is not scaled |
| `element:point(seconds)` | The mouse pointer glides to a button, for a lesson. It never clicks |

The handler gets `ui` with `window`, `name`, `event`, `shift`, `ctrl`, `element`, and `wheel` as 1 up or -1 down. When a handler fails, the game's own action still works and the log names the line.
