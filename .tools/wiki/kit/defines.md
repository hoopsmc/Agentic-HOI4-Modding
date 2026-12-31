# Defines

<!-- kit:page -->

<!-- kit:begin id="review" build="1.20.3.0" checked="2026-12-31" sources="common/defines/" -->
**Kit page (HOI4 1.20.3.0, 2026-12-31).** Written from the three files in `common/defines/`, counted by script. The override, load order and reload statements tagged `[game-tested 1.19.4.1]` come from HOI4 Live Tools runs of 2026-11-02 and were not repeated on 1.20.3. The page deliberately holds no value tables: the installed files carry every value with its comment and change with each game update.
<!-- kit:end id="review" -->

Defines are the engine's numbers and switches: dates, costs, limits, AI weights, colors and sizes. This page says where they are, how to read one and how to change one. It lists no values, because the installed files are the only current source.

## Find a define

Search the installed files for the name. Each line holds the name, the value and, for most, the developer's comment. Never quote a default from memory or from a page.

```
grep -n "EVENT_TIMEOUT_DEFAULT" "GAME/common/defines/00_defines.lua"
```

For a define whose name you do not know, search the comments for a plain word such as `volunteer` or `supply`.

| File | Table | Content |
| --- | --- | --- |
| `00_defines.lua` | `NDefines` | Gameplay and AI: 28 categories, about 3,250 defines. [vanilla-confirmed 1.20.3] `common/defines/00_defines.lua` |
| `00_graphics.lua` | `NDefines_Graphics` | Map, interface, sound and graphics: 9 categories, about 1,260 defines. [vanilla-confirmed 1.20.3] `common/defines/00_graphics.lua` |
| `01_career_profile.lua` | `NDefines_CareerProfile` | Career profile: `NCareerProfile` and `NCareerProfileGUI`. [vanilla-confirmed 1.20.3] `common/defines/01_career_profile.lua` |

The last line of the second and third file copies its categories into `NDefines`, so `NDefines.NGraphics.X` and `NDefines.NCareerProfile.X` work. [vanilla-confirmed 1.20.3] `common/defines/`

## Categories

| Area | Category |
| --- | --- |
| Start and end dates, game speed, loop and timeout limits | `NGame` |
| Diplomacy, factions, volunteers, peace | `NDiplomacy`, `NFactions` |
| Country, politics, resistance, occupation | `NCountry`, `NPolitics`, `NResistance` |
| Production, market, trade, buildings, industry organisations | `NProduction`, `NMarket`, `NTrade`, `NBuildings`, `NIndustrialOrganisation` |
| Research, doctrines, special projects, raids, focuses | `NTechnology`, `NDoctrines`, `NProject`, `NRaids`, `NFocus` |
| Land, air, naval, supply, railway guns | `NMilitary`, `NDeployment`, `NAir`, `NNavy`, `NSupply`, `NRailwayGun` |
| Intelligence, operatives, characters | `NIntel`, `NOperatives`, `NCharacter` |
| AI | `NAI`, `NAITheatre` |
| Map geography | `NGeography` |

## Overrides

Put only the values you change in your own file under `common/defines/`, one assignment per line with no trailing comma:

```
NDefines.NCountry.STARTING_COMMAND_POWER = 10
NDefines.NGame.END_DATE = "1960.1.1.1"
```

- Never ship a copy of a vanilla define file. A file with the same name replaces the vanilla one, so every define the copy lacks is missing, and each update adds defines. [game-tested 1.19.4.1] a shortened copy of `01_career_profile.lua` logged a define error naming the missing define
- Assign single values. A mod file that rebuilds the table, such as `NDefines = { NCountry = { STARTING_COMMAND_POWER = 10 } }`, replaces every other define, and the game reported them all missing and crashed at load. [game-tested 1.19.4.1] a mod file in table form, read from error.log
- Name the file so that it sorts after `01_career_profile.lua`, for example `zz_my_mod_defines.lua`. A file that sorts before `00_defines.lua` runs before `NDefines` exists and fails to load. [game-tested 1.19.4.1] a `00_a.lua` override logged "attempt to index global 'NDefines'"
- The console command `reload defines` reloads them without a restart. [game-tested 1.19.4.1] the console replied "defines reloaded!"
- A value can be a number, an expression such as `7 * 24`, a string, `true` or `false`, or an array such as `{ 0.1, 0.2 }`. Replace a whole array, with the same number of entries unless the comment allows another. [vanilla-confirmed 1.20.3] `common/defines/00_defines.lua`
