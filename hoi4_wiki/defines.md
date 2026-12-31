# Defines

Defines are the engine's numbers and switches: dates, costs, limits, AI weights, colors and sizes. This page says where they are, how to read one and how to change one. It lists no values, because the installed files are the only current source.

## Find a define

Search the installed files for the name. Each line holds the name, the value and, for most, the developer's comment. Never quote a default from memory or from a page.

```
grep -n "EVENT_TIMEOUT_DEFAULT" "GAME/common/defines/00_defines.lua"
```

For a define whose name you do not know, search the comments for a plain word such as `volunteer` or `supply`.

| File | Table | Content |
| --- | --- | --- |
| `00_defines.lua` | `NDefines` | Gameplay and AI: 28 categories, about 3,250 defines. |
| `00_graphics.lua` | `NDefines_Graphics` | Map, interface, sound and graphics: 9 categories, about 1,260 defines. |
| `01_career_profile.lua` | `NDefines_CareerProfile` | Career profile: `NCareerProfile` and `NCareerProfileGUI`. |

The last line of the second and third file copies its categories into `NDefines`, so `NDefines.NGraphics.X` and `NDefines.NCareerProfile.X` work.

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

- Never ship a copy of a vanilla define file. A file with the same name replaces the vanilla one, so every define the copy lacks is missing, and each update adds defines.
- Assign single values. A mod file that rebuilds the table, such as `NDefines = { NCountry = { STARTING_COMMAND_POWER = 10 } }`, replaces every other define, and the game reported them all missing and crashed at load.
- Name the file so that it sorts after `01_career_profile.lua`, for example `zz_my_mod_defines.lua`. A file that sorts before `00_defines.lua` runs before `NDefines` exists and fails to load.
- The console command `reload defines` reloads them without a restart.
- A value can be a number, an expression such as `7 * 24`, a string, `true` or `false`, or an array such as `{ 0.1, 0.2 }`. Replace a whole array, with the same number of entries unless the comment allows another.
