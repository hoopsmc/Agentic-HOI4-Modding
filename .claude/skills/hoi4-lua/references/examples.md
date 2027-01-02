# Lua: worked examples

Part of the [hoi4-lua](../SKILL.md) skill. Examples 1 to 5 follow the extender's own [example mod](https://github.com/hoopsmc/hoi4-script-extender/tree/v0.4.0/examples/lua), whose council, road and regions ran in the game. In the form printed here all examples ran only in a made-up game without HOI4, so look at yours in the game.

Every example lives in `common/lua/vrn_<topic>.lua` and begins with `vrn = vrn or {}`. `hse_feature_lua` is the stub of the skill.

## 1. A reward from several things at once

```lua
vrn = vrn or {}

local function worth()
    local power = 30 + 0.6 * hoi4.get("num_of_factories")
    if hoi4.trigger.has_war(true) then power = power * 0.5 end
    for _ = 1, hoi4.get("vrn_council_visits") do power = power / 2 end
    return math.floor(math.max(5, math.min(150, power)))
end

function vrn.council_reward()
    hoi4.effect.add_political_power(worth())
    hoi4.set("vrn_council_visits", hoi4.get("vrn_council_visits") + 1)
end

function vrn.council_open()
    hoi4.tooltip("vrn_council_open_tt")
    return worth() > 5
end
```

```
vrn_ask_council = {
	visible = { hse_feature_lua = yes }
	available = { lua = "vrn.council_open" }
	cost = 25
	days_re_enable = 60
	complete_effect = { lua = "vrn.council_reward" }
	ai_will_do = { base = 1 }
}
```

The button shows the real number of this moment by itself, because the effect is rehearsed for the tooltip.

## 2. The best target among the neighbours

```lua
vrn = vrn or {}

local WEAKER, RICHER, AT_WAR = 60, 1.5, 25

function vrn.rival()
    hoi4.tooltip("vrn_rival_tt")
    local own = math.max(hoi4.get("num_divisions"), 1)
    local best, most
    hoi4.each("neighbor_country", "NOT = { is_in_faction_with = ROOT } NOT = { is_subject_of = ROOT }", function()
        local points = WEAKER * (1 - hoi4.get("num_divisions") / own) + RICHER * hoi4.get("num_of_factories")
        if hoi4.trigger.has_war(true) then points = points + AT_WAR end
        if not most or points > most then
            best, most = hoi4.country("THIS"), points
        end
    end)
    if best then
        hoi4.set("vrn_target", best)
        hoi4.effect.add_ai_strategy { type = "antagonize", id = best, value = 100 }
    end
end
```

`[?vrn_target.GetName]` shows the choice in any text.

## 3. Sort and take the first three

```lua
vrn = vrn or {}

function vrn.help_the_poorest()
    local states = {}
    hoi4.each("owned_state", "is_controlled_by = ROOT", function()
        local works = hoi4.get("arms_factory_level") + hoi4.get("industrial_complex_level")
        states[#states + 1] = { id = hoi4.state("THIS"), need = hoi4.get("state_population_k") / (1 + works) }
    end)
    table.sort(states, function(a, b)
        if a.need ~= b.need then return a.need > b.need end
        return a.id < b.id
    end)
    for place = 1, math.min(3, #states) do
        hoi4.scope(states[place].id, function()
            hoi4.set("PREV.vrn_helped_" .. place, "THIS")
            hoi4.effect.add_extra_state_shared_building_slots(1)
        end)
    end
end
```

The second line of the comparison settles a tie, so the same game gives the same list.

## 4. One step on a road

A monster walks toward the capital of its prey, one state each week. A ward of the player blocks a state.

```lua
vrn = vrn or {}

function vrn.monster_step()
    local here, goal = hoi4.state("global.vrn_monster_state"), hoi4.state("global.vrn_monster_goal")
    if not here or not goal then return end
    local road = hoi4.path(here, goal, function(state)
        return hoi4.scope(state, function()
            if hoi4.trigger.has_state_flag("vrn_ward") then return nil end
            return 1 + hoi4.get("infrastructure_level") / 5
        end)
    end)
    hoi4.set("global.vrn_monster_next", road and road[2] or here)
end
```

Script then moves the monster, burns the state it left with `hse_ground_burned` and warns the country on `vrn_monster_next`. The player sees where it goes and can put a ward in its way.

## 5. Land that breaks away

```lua
vrn = vrn or {}

function vrn.cut_off()
    local states = {}
    hoi4.each("owned_state", function() states[#states + 1] = hoi4.state("THIS") end)
    local regions = hoi4.regions(states)
    for number = 2, #regions do
        for _, state in ipairs(regions[number]) do
            hoi4.scope(state, function() hoi4.effect.set_state_flag("vrn_cut_off") end)
        end
    end
    hoi4.set("vrn_regions", #regions)
end
```

## 6. A choice with its reason

Who leads the defence? The wounded stay at home while somebody fitter is there, then the best score goes. The reason number becomes one sentence.

```lua
vrn = vrn or {}

local STRONGEST, ONLY_ONE, ALL_HURT = 1, 2, 3
local CAPTAINS = {
    { key = "vrn_asa", strength = 40 },
    { key = "vrn_bero", strength = 55 },
    { key = "vrn_cem", strength = 30 },
}

function vrn.captain()
    local ready, hurt = {}, {}
    for number, one in ipairs(CAPTAINS) do
        if hoi4.trigger.has_country_flag(one.key .. "_alive") then
            local health = hoi4.get(one.key .. "_health", 100)
            local list = health < 60 and hurt or ready
            list[#list + 1] = { number = number, points = one.strength + 0.3 * health }
        end
    end
    local list = #ready > 0 and ready or hurt
    local best
    for _, one in ipairs(list) do
        if not best or one.points > best.points then best = one end
    end
    hoi4.set("vrn_captain", best and best.number or 0)
    hoi4.set("vrn_captain_reason", list == hurt and ALL_HURT or #list == 1 and ONLY_ONE or STRONGEST)
    hoi4.set("vrn_no_answer", 0)
end
```

Script checks `vrn_captain`, carries the choice out, and a scripted localisation turns the reason into words: "She is the only one fit to ride."

## 7. What the computer opponent does next

Each option is a row with its own score. A new option is one more row.

```lua
vrn = vrn or {}

local PLANS = {
    { effect = "vrn_ai_fortify", score = function() return hoi4.trigger.has_war(true) and 60 or 10 end },
    { effect = "vrn_ai_trade", score = function() return 40 - hoi4.get("political_power") / 10 end },
    { effect = "vrn_ai_raid", score = function() return hoi4.get("num_divisions") - 20 end },
}

function vrn.plan()
    local best, most
    for _, plan in ipairs(PLANS) do
        local points = plan.score()
        if points > 0 and (not most or points > most) then best, most = plan, points end
    end
    if not best then return end
    hoi4.effect[best.effect](true)
    hoi4.log("vrn plan", hoi4.country("THIS"), best.effect, most)
end
```

The three effects are ordinary scripted effects that check their own conditions and costs.

## 8. A window that answers

**Known fault in 0.4.0: Lua does not find the controls of a window.** Use a scripted GUI for now. The repair is planned for 0.4.1. Keep this one for later.

The window `vrn_council_window` with the text box `vrn_debt` and the button `vrn_pay` is an ordinary scripted window.

```lua
local WINDOW = "vrn_council_window"

local function refresh()
    hoi4.element(WINDOW, "vrn_debt"):set_text("vrn_debt_line")
    hoi4.element(WINDOW, "vrn_pay"):set_enabled(hoi4.get("vrn_debt") > 0)
end

hoi4.on_open(WINDOW, refresh)
hoi4.element(WINDOW, "vrn_pay"):on("click", function(ui)
    local part = ui.shift and 50 or 10
    hoi4.effect.add_political_power(-part)
    hoi4.set("vrn_debt", math.max(0, hoi4.get("vrn_debt") - part))
    refresh()
end)
```

`vrn_debt_line` is a localisation key with `[?vrn_debt|0]`, so each language has its own sentence.
