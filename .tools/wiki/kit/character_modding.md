# Character modding

<!-- kit:begin id="review" build="1.20.3.0" checked="2026-12-31" revision="99479" sources="common/characters/ common/characters/_documentation.md common/country_leader/ common/unit_leader/ common/scientist_traits/ common/special_projects/specialization/ common/ideologies/ common/opinion_modifiers/ common/on_actions/ common/operations/ common/raids/ history/general/ history/countries/ interface/ dlc/ documentation/effects_documentation.md documentation/triggers_documentation.md documentation/" -->
Re-checked on 1.20.3.0 by script: every character in `common/characters/` (roles, keys, portraits, advisors, leaders, scientists, instances), the trait and skill files, character effect use counts, the documented names and the `hoi4.exe` messages. Counts moved; portrait sprite counts now include `integrated_dlc/`.
Not checked: wiki prose line by line and the wiki examples by loading them. Game-tested claims are from 1.19.4.1. `UKR_nestor_makhno` is the wiki's own example character.
<!-- kit:end id="review" -->

<!-- kit:begin id="char-vanilla-roles" at="section:quick-checklist" -->
What vanilla `common/characters/` contains, counted over 5,470 characters in 232 files (parsed with a script, `instance` blocks included).

- Vanilla uses exactly 11 top-level keys in a character: `name`, `portraits`, `gender`, `advisor`, `country_leader`, `corps_commander`, `field_marshal`, `navy_leader`, `scientist`, `instance` and `allowed_civil_war`. Characters that have each key: `portraits` 4,997, `advisor` 3,771, `name` 3,635, `corps_commander` 632, `country_leader` 560, `instance` 473, `navy_leader` 138, `scientist` 106, `allowed_civil_war` 100, `field_marshal` 99, `gender` 60. The `gender` lines are `female` (36) and `male` (24); none writes `undefined`. [vanilla-confirmed 1.20.3] `common/characters/`.
- There are six roles: `country_leader`, `corps_commander`, `field_marshal`, `navy_leader`, `advisor`, `scientist`. There is no air commander role and no operative role in the character files; air appears only as the `air_chief` advisor slot and the `specialization_air` scientist specialization. [vanilla-confirmed 1.20.3] `common/characters/`.
- Operatives are created with `create_operative_leader` (country scope), not in character files. The documentation still runs the operative effects and triggers in character scope (`is_operative`, `has_nationality`, `is_operative_captured`, `capture_operative`, `free_operative`, `kill_operative`, `turn_operative`), so an operative is addressed as a character scope even though the wiki intro says operatives are not characters. [docs] `documentation/effects_documentation.md`, `documentation/triggers_documentation.md`
- A character can hold several roles. 425 characters have an `advisor` role together with at least one of `corps_commander`, `field_marshal` or `navy_leader`; 290 of them have both blocks at the top level and the rest get one through an `instance`. 123 characters define no role block at all. [vanilla-confirmed 1.20.3] `common/characters/`.
- `allowed_civil_war = { ... }` sits at the top level of 100 characters (116 uses in all) and holds triggers, scripted ones such as `NOR_char_cw_democratic = yes` (`common/characters/NOR.txt`) or plain ones such as `has_government = fascism`. [vanilla-confirmed 1.20.3] It decides which side of a civil war keeps the character, with a catch for unit leaders. In a fascist civil war started by `start_civil_war` on NOR, the democratic-only prime minister stayed with NOR, and the two fascist-only characters went to the rebel country. Two characters whose `allowed_civil_war` fails on both sides stayed with NOR. The king and Trotskij, who have unit leader roles (navy leader and corps commander), were listed under both NOR and the rebel country. [game-tested 1.19.4.1] HOI4 Live Tools run, 2026-11-02, start_civil_war on NOR, holder of each character read in game.log right after and one day later. The unit leader roles may be why those two were listed twice, but the logs do not show it, and only one civil war (fascism on NOR) was run.
- `can_be_captured = no` is documented as an optional character key (default yes). See [Captured generals](#captured-generals) under "Unit leaders". [docs] `common/characters/_documentation.md`.
<!-- kit:end id="char-vanilla-roles" -->

<!-- kit:begin id="char-portraits-vanilla" at="section:portraits" -->
Portrait references in vanilla characters, counted over the 7,652 values inside `portraits = { }` blocks of `common/characters/` (`instance` blocks included).

| Slot | Values |
| --- | --- |
| `army` / `small` | 4,459 |
| `army` / `large` | 1,233 |
| `civilian` / `large` | 1,015 |
| `civilian` / `small` | 877 |
| `navy` / `small` | 41 |
| `navy` / `large` | 27 |

- Prefixes of the values: `GFX_portrait_` 4,188, `GFX_idea_` 3,288 (small portraits reuse idea sprites), `GFX_Portrait_` with a capital P 119, other `GFX_` prefixes 54, direct file paths 3. [vanilla-confirmed 1.20.3] `common/characters/`.
- Sprites declared in `interface/`, `dlc/*/interface/` and `integrated_dlc/*/interface/`: 3,860 start with `GFX_portrait_` and 414 with `GFX_Portrait_`, so both casings are in use. 12 character references differ from a declared sprite only in letter case, for example `GFX_portrait_Europe_Generic_1` against a declared `GFX_Portrait_Europe_Generic_1`. Copy the declared name exactly. [vanilla-confirmed 1.20.3] `interface/`, `dlc/*/interface/`, `integrated_dlc/*/interface/`, `common/characters/`. Portrait lookup is case-sensitive: a name that differs from the declared sprite only in case is treated as missing. Three mod country leaders of the moderatism ideology were promoted for DEN. One with `large = GFX_Portrait_Europe_Generic_1` showed the vanilla texture (a suit with a red tie and a pin). One with `GFX_portrait_Europe_Generic_1` (lower case `p`, declared nowhere) showed a different generic face in a uniform, and one with a sprite that does not exist showed a third generic face. No error.log line named either sprite, so a missing country leader portrait falls back to a generic face without any log line. Vanilla references that differ only in case are expected to fall back the same way, but the vanilla Knud Bach instances were not tested (the DLC could not be turned off without the launcher). Only the politics view was checked, and other sprite uses such as GUI and ideas were not tested. [game-tested 1.19.4.1] HOI4 Live Tools run, 2026-11-02, one-mod launch, politics view screenshots and error.log read.
- 1,159 of the 7,649 `GFX_` references have no sprite declared in `interface/`, `dlc/*/interface/` or `integrated_dlc/*/interface/` (6,490 do). Vanilla ships these dangling references, so a clean game log does not prove a portrait works. [vanilla-confirmed 1.20.3] `common/characters/`, `interface/`, `dlc/*/interface/`, `integrated_dlc/*/interface/`.
<!-- kit:end id="char-portraits-vanilla" -->

<!-- kit:begin id="char-advisor-vanilla" at="section:advisors" -->
What vanilla `advisor` blocks contain, counted over 4,522 blocks (`instance` blocks included). All counts: [vanilla-confirmed 1.20.3] `common/characters/`.

- Slots used: `political_advisor` 1,906, `high_command` 937, `theorist` 515, `army_chief` 456, `air_chief` 358, `navy_chief` 350. These are the six slots in the table above.
- Every block has `slot`, `idea_token` and `traits` (4,522 of 4,522), so `idea_token` is not optional in practice. Other keys: `allowed` 4,484, `ai_will_do` 2,936, `cost` 1,975, `available` 1,537, `ledger` 1,463, `visible` 855, `do_effect` 231, `on_add` 196, `on_remove` 178, `name` 75, `can_be_fired` 63, `research_bonus` 15, `removal_cost` 2, `always_show_on_actions_tooltip` 2, `modifier` 1. The wiki page covers `do_effect`, `name` and `research_bonus` only through "everything else is identical to ideas"; `always_show_on_actions_tooltip = yes` (2 blocks in `common/characters/AST.txt`, next to `on_add`) is in neither the wiki nor `documentation/`. [vanilla-confirmed 1.20.3] It is also a string in `hoi4.exe`, and its effect is [unverified].
- Advisor-only triggers and effects in the documentation: `has_advisor_role = slot`, `is_hired_as_advisor`, `is_advisor`, `is_political_advisor`, `is_theorist`, `is_army_chief`, `is_navy_chief`, `is_air_chief`, `is_high_command`, `advisor_can_be_fired` (false when the character has no matching advisor role, so test `has_advisor_role` first), and `not_already_hired_except_as = slot` for a character with several advisor roles that must be hired in one only (24 vanilla uses). [docs] `documentation/triggers_documentation.md`
- `set_can_be_fired_in_advisor_role = { character = id slot = political_advisor value = no }` changes the `can_be_fired` flag after the start; `slot` is mandatory if the character has several advisor roles, and the character-scope form omits `character`. [docs] `documentation/effects_documentation.md`
- `add_advisor_role = { character = id advisor = { slot = air_chief idea_token = x traits = { ... } } activate = yes }` adds a role during play and `activate = yes` hires at once; `deactivate_advisor = idea_token` dismisses. `hoi4.exe` carries the message that an advisor role created through script cannot contain effects or triggers, which matches the wiki text above. [docs] `documentation/effects_documentation.md`. The game logs it: an `on_add` block inside the advisor block of `add_advisor_role` was refused with "advisor role created via script cannot contain any effects or triggers. Only database advisor role can.", the role could not be activated afterwards, and the effect did not run (stability unchanged). [game-tested 1.19.4.1] HOI4 Live Tools run, 2026-11-02, scripted effect, error.log and game.log. The tests of whether the advisor was hired are not reliable.
<!-- kit:end id="char-advisor-vanilla" -->

<!-- kit:begin id="char-country-leader-vanilla" at="section:country-leaders" -->
What vanilla `country_leader` blocks contain, counted over 782 blocks (`instance` blocks included). All counts: [vanilla-confirmed 1.20.3] `common/characters/`, `common/ideologies/00_ideologies.txt`.

- Keys used: `ideology` 782, `expire` 780, `id` 761, `traits` 551. No vanilla block sets `desc`. The wiki calls `id` a leftover to omit; vanilla still writes it (usually `id = -1`), so it is harmless.
- `expire` is written as `YYYY.M.D.H` in 744 blocks (for example `1965.1.1.1`) and as `YYYY.M.D` in 36.
- `ideology` always names a sub-ideology. Vanilla characters use 21 of the 22 types in the table above; `buddhist_socialism` never appears. `common/ideologies/00_ideologies.txt` defines 22 types in 4 groups, which matches the table. Most used: `despotism` 169, `fascism_ideology` 90, `marxism` 82, `conservatism` 79.
- The two opinion modifiers behind the wiki's "+20" and "+10" are `same_ruling_party` (value 20, shown as "Same Ruling Party") and `similar_ruling_party` (value 10, shown as "Same Ideology"); `different_party_types` is -10 ("Different Ideology"). [vanilla-confirmed 1.20.3] `common/opinion_modifiers/00_opinion_modifiers.txt`, `localisation/english/diplomacy_l_english.yml`. Which pair of leaders triggers which one differs from the wiki's "same party +20, same ideology group +10". In the diplomacy view as GER, ITA showed +10 both ways with the tooltip "Same Ideology: +10" (GER NSDAP nazism and ITA PNF, both in the fascism group), while FRA, JAP, SOV, ENG and USA showed -10 and POL's tooltip read "Different Ideology: -10". As ENG, FRA and USA showed +20 both ways, and FRA's tooltip read "Same Ruling Party: +20", although ENG (Conservative Party) and FRA (Parti Radical) have different party names and are both democratic. So two democratic countries with different party names got Same Ruling Party +20, and two fascist countries with different parties got only Same Ideology +10. What the engine compares for the two cases was not tested. [game-tested 1.19.4.1] HOI4 Live Tools run, 2026-11-02, diplomacy view and opinion tooltips, screenshots.
<!-- kit:end id="char-country-leader-vanilla" -->

<!-- kit:begin id="char-unit-leader-vanilla" at="section:unit-leaders" -->
The skill table above is partly out of date. Per-level values live in `common/unit_leader/00_*_skills.txt`; each file is a block (`leader_attack_skills`, `leader_defense_skills`, `leader_planning_skills`, `leader_logistics_skills`, `leader_maneuvering_skills`, `leader_coordination_skills`, `leader_skills`) of numbered levels with an XP `cost`, a `type` (`corps_commander`, `field_marshal`, `navy`, and `operative` for `leader_skills`) and a `modifier`. All rows: [vanilla-confirmed 1.20.3] `common/unit_leader/`.

| Skill | Levels defined | Modifier per level |
| --- | --- | --- |
| `attack_skill` | 10 | army `offence` +0.025; navy `naval_damage_factor` +0.05 |
| `defense_skill` | 10 | army `defence` +0.025; navy `naval_defense_factor` +0.05 |
| `planning_skill` | 10 | army `planning_speed` +0.05 and `max_planning` +0.02 |
| `logistics_skill` | 10 | army `supply_consumption_factor` -0.025 |
| `maneuvering_skill` | 10 | navy `positioning` +0.025 and `naval_retreat_speed` +0.01 |
| `coordination_skill` | 10 | navy `naval_coordination` 0.01, 0.03, 0.05, 0.07, 0.09, 0.12, 0.14, 0.16, 0.18, 0.20 (not a flat step) |
| `skill` | 9 (navy, corps commander, field marshal) | none: for those three types every `modifier` block in `leader_skills` is empty (the navy ones are commented out), so overall `skill` only sets the level; the wiki's "+5% hit chance, +2% coordination" for navy `skill` has no counterpart in 1.20.3 |

The navy entries in `leader_planning_skills` and `leader_logistics_skills` carry `naval_hit_chance` and `naval_coordination`, but none of the 168 `navy_leader` blocks sets a planning or logistics skill, so no vanilla character reaches those entries. [vanilla-confirmed 1.20.3] `common/characters/`. A script could not set them on a navy leader in a test: a recruited `navy_leader` given `planning_skill = 6` and `logistics_skill = 6` read as not above 0 for both. [game-tested 1.19.4.1] HOI4 Live Tools run, 2026-11-02, scripted effect and game.log. The triggers may simply not read navy leaders, so the kept value was not seen.

Vanilla characters stay low: `skill` is 1 to 5 for every unit leader type; corps commander and navy `attack_skill`, navy `defense_skill` and navy `coordination_skill` reach 6; navy `maneuvering_skill` reaches 4. The wiki examples with `skill = 10` are above the 9 levels `leader_skills` defines. [vanilla-confirmed 1.20.3] `common/characters/`. Above the defined levels, `skill = 9` was kept, but `skill = 10` on a recruited corps commander read as at most 8, so it was neither kept nor capped at 9. The attack, defense, planning and logistics skills of that commander kept 10 (each read above 9 TRUE and above 10 FALSE). [game-tested 1.19.4.1] HOI4 Live Tools run, 2026-11-02, scripted effect and game.log. The overall value for `skill = 10` was not printed, only that it is not above 8, so a reset to a default is possible.

Vanilla unit leader blocks use only these keys: `skill`, `attack_skill`, `defense_skill`, `traits`, `legacy_id` (707 of 796 corps commanders), `visible`, plus `planning_skill` and `logistics_skill` (army) or `maneuvering_skill` and `coordination_skill` (navy). Counts: 796 `corps_commander`, 135 `field_marshal`, 168 `navy_leader` blocks. [vanilla-confirmed 1.20.3] `common/characters/`.

#### Captured generals

Defeated deployed generals can be captured in 1.20.3. All rows: [docs] `common/characters/_documentation.md`, `documentation/effects_documentation.md`, `documentation/triggers_documentation.md`; vanilla counts are [vanilla-confirmed 1.20.3] over `common/`.

| Name | Kind and scope | Notes |
| --- | --- | --- |
| `can_be_captured = no` | character key | Default yes. A character with a country leader role is always treated as uncapturable. The only 2 vanilla uses are `no` inside `instance` blocks of `PRC_mao_zedong` in `common/characters/PRC.txt`. |
| `can_be_captured = yes` | trigger, CHARACTER | Whether the character can be captured while deployed in a division. |
| `capture_by` | effect | Captures the unit leader in scope. `capture_by = TAG`, `capture_by = FROM` or `capture_by = { country = TAG province = 1234 }` (the province where the leader is held is optional). The documentation lists the scope as `any`; vanilla runs it with the leader as scope. 3 vanilla uses. |
| `release_from_captivity = yes` | effect, CHARACTER | Releases the captured army leader; no effect if not captured. 3 uses, all in `common/raids/land_infiltration_raids.txt`. |
| `release_captured_generals_from` | effect, COUNTRY | The scoped country (the captor) releases the generals it holds from the target: `release_captured_generals_from = TAG`, or `{ target = TAG province = id }` for only those held in one province. 2 uses in `common/operations/00_operations.txt`. |
| `is_general_captured = yes` | trigger, CHARACTER | True when the leader is captured by any country. |
| `has_any_captured_general = yes` | trigger, COUNTRY | True when any general of the scoped country is captured by another country. |
| `has_any_general_captured_by = TAG` | trigger, COUNTRY | True when the scoped country has a leader captured by the target. |

Vanilla wiring: the `on_deployed_leader_defeated` on action in `common/on_actions/00_on_actions.txt` checks `can_be_captured = yes`, then runs `capture_by = FROM`; a leader that cannot be captured, such as a country leader, instead gets the `wounded` trait for 90 days. [vanilla-confirmed 1.20.3] `common/on_actions/00_on_actions.txt`.
<!-- kit:end id="char-unit-leader-vanilla" -->

<!-- kit:begin id="char-scientist-vanilla" at="section:scientists" -->
Scientist roles in 1.20.3.

1. The documented keys of `scientist = { }` are `desc`, `traits`, `skills` and `visible` (trigger, ROOT is the character). Every specialization starts at level 1 and `skills = { specialization_land = 2 }` overrides only those listed. [docs] `common/characters/_documentation.md`
2. The wiki says specializations after the first are ignored. The documentation says each listed one overrides its level, and vanilla has one scientist that lists two (`SOV_igor_kurchatov`: `specialization_nuclear = 2` and `specialization_naval = 2`). [docs] `common/characters/_documentation.md`; [vanilla-confirmed 1.20.3] `common/characters/SOV.txt`. The game keeps the second entry: a recruited scientist with `specialization_nuclear = 3` and `specialization_naval = 4` read as level 3 in nuclear and level 4 in naval (the level tests were above 2 TRUE and above 3 FALSE for nuclear, above 3 TRUE and above 4 FALSE for naval). [game-tested 1.19.4.1] HOI4 Live Tools run, 2026-11-02, scripted effect and game.log. The wiki's "ignored" is wrong for this build.
3. Vanilla has 107 scientist roles; 106 list one specialization and 1 lists two. The four specializations are `specialization_air` (48 entries), `specialization_nuclear` (29), `specialization_naval` (16) and `specialization_land` (15), defined in `common/special_projects/specialization/specializations.txt`. [vanilla-confirmed 1.20.3] `common/characters/`, `common/special_projects/specialization/`
4. Scientist traits come from their own database, `common/scientist_traits/00_traits.txt` (21 traits, each a top-level block). All 145 trait references in vanilla scientist roles resolve there, although the character documentation still says the traits come from the country leader database. The folder documentation says scientist traits only affect special projects, so use only modifiers that apply to them. [vanilla-confirmed 1.20.3] `common/scientist_traits/00_traits.txt`, `common/characters/`; [docs] `common/scientist_traits/_documentation.md`
5. Role effects: `add_scientist_role`, `remove_scientist_role`, `add_scientist_trait`, `add_scientist_level`, `add_scientist_xp`, `injure_scientist_for_days`, `generate_scientist_character`; triggers `has_scientist_level`, `has_scientist_specialization`, `is_active_scientist`, `is_scientist_injured`. A role added through `add_scientist_role` cannot carry a `visible` trigger. Vanilla uses `generate_scientist_character` 3 times and `add_scientist_role` never. [vanilla-confirmed 1.20.3] [docs] `documentation/effects_documentation.md`, `documentation/triggers_documentation.md`
6. The known bug above was seen in 1.19.4.1. A mod scientist with `desc = B2_DESC`, localised as "B2 desc visible", was recruited for GER and appeared in the Scientists list as a card with the name only. The hover tooltip of the name and of the portrait showed the name and the skill levels (Aerodynamics and Avionics skill, Inexperienced, 0 / 100). The desc text appeared nowhere. The scientist was not assigned to a facility, so the facility window with an assigned scientist was not checked. [game-tested 1.19.4.1] HOI4 Live Tools run, 2026-11-02, scientist recruited from the console, list and tooltip screenshot.
<!-- kit:end id="char-scientist-vanilla" -->

<!-- kit:begin id="char-full-example-notes" at="section:full-example" -->
`UKR_nestor_makhno` is the wiki's own example, not a vanilla character (0 vanilla files use the id). `SOV_georgy_zhukov` is the vanilla character; the vanilla version also sets `cost = 150` in the advisor block. No vanilla `country_leader` block sets `desc`, so the example's `desc` line has no vanilla precedent. [vanilla-confirmed 1.20.3] `common/characters/SOV.txt`, `common/characters/`.
<!-- kit:end id="char-full-example-notes" -->

<!-- kit:begin id="char-instances-vanilla" at="section:instances" -->
Vanilla has 902 `instance` blocks in 473 characters, and every block has an `allowed` trigger. 414 characters have 2 instances (typically a `has_dlc` check and its `NOT`), 52 have 1, 6 have 3 and 1 has 4. The 52 single-instance characters show that one gated instance is valid; the wiki's "must have multiple instances" is not a hard rule. `allowed` starts with `has_dlc` in 467 instances and with `NOT` in 421. [vanilla-confirmed 1.20.3] `common/characters/`.
<!-- kit:end id="char-instances-vanilla" -->

<!-- kit:begin id="char-leader-effects" at="section:using-in-game" -->
Exact behaviour of the character effects this section names. Syntax: [docs] `documentation/effects_documentation.md`; counts: [vanilla-confirmed 1.20.3] over `common/`, `events/` and `history/`.

- `recruit_character = id` runs in country scope. All 5,673 vanilla uses sit in 257 files under `history/countries/`; none is anywhere else, and `generate_character` (128 uses) is only in `history/general/`. [vanilla-confirmed 1.20.3] `hoi4.exe` contains the text "recruit_character should only happen in game/history files in order to be executed only at game start", and also "cannot be assigned to ... as it is already assigned to ...", so one character belongs to one country at a time. The documentation sets no timing limit, so treat history-only as a convention. Outside history it works at run time: a `recruit_character` in a scripted effect run from the console put the character into the country, and the game printed a load warning for each such line ("recruit_character should only happen in game/history files in order to be executed only at game start"). [game-tested 1.19.4.1] HOI4 Live Tools run, 2026-11-02, scripted effect, game.log and error.log. Do not recruit in events or focuses without testing.
- `promote_character` has a country form (`promote_character = id`, or `{ character = id ideology = x }`) and a character form (`promote_character = yes`, `= ideology`, or `{ ideology = x }`). The ideology is mandatory only when the character has several country leader roles. 401 vanilla uses. [docs]
- `add_country_leader_role = { character = id promote_leader = yes country_leader = { ideology = x expire = "1965.1.1.1" traits = { ... } } }` (`character` is optional in character scope). `hoi4.exe` has the messages "Character already has a country leader role for ideology:" and "Character already has a country leader role with this ideology", so adding a second role for an ideology the character already leads for is refused; check with `has_ideology = x` in character scope first. 914 vanilla uses. [vanilla-confirmed 1.20.3] [docs] for syntax. The refusal is real: a second `add_country_leader_role` for `fascism_ideology` logged "Character already has a country leader role for ideology: Fascism" with the file and line, and the rest of the effect kept running. [game-tested 1.19.4.1] HOI4 Live Tools run, 2026-11-02, scripted effect and error.log. The number of roles was not read, and an ideology group name (`fascism`) was replaced by `fascism_ideology` in the test.
- `remove_country_leader_role = { character = id ideology = x }` removes one leader role. 113 vanilla uses.
- `set_character_name` takes the new name, not a character token. Block form: `set_character_name = { character = id name = KEY_OR_TEXT }` in country scope, with `character` dropped inside a character scope; `name` is a localisation key or a literal. Scalar form in character scope: `set_character_name = KEY`. Vanilla passes keys such as `ITA_benito_mussolini_roman_emperor`. 12 vanilla uses.
- `kill_country_leader = yes` (country scope) removes the leader completely and makes the next in line the new party and country leader (42 uses). `retire_country_leader` (163 uses) removes the leader from party leadership and also hands over to the next in line. The documentation matches the wiki's kill/retire split for this pair, but its texts for `kill_ideology_leader` (9 uses) and `retire_ideology_leader` (21 uses) are the other way round, so do not rely on the ideology pair. Prefer `promote_character`, `retire_character` and `remove_country_leader_role`, which name the character.
- `retire_character = id` (country) and `retire = yes` (character) remove the character from the country with all roles; `set_nationality` brings them back. 344 and 42 vanilla uses.
- `set_portraits = { character = id civilian = { large = GFX_x small = GFX_y } army = { ... } }` (country scope; `character` is dropped in character scope). 55 vanilla uses.
<!-- kit:end id="char-leader-effects" -->

<!-- kit:begin id="char-effects-reference" at="section:using-in-game" -->
#### Character effects and triggers in the documentation

Documented names this page never lists. Scopes and meanings: [docs] `documentation/effects_documentation.md`, `documentation/triggers_documentation.md`. Use counts: [vanilla-confirmed 1.20.3].

| Name | Scope | What it does |
| --- | --- | --- |
| `add_corps_commander_role`, `add_field_marshal_role`, `add_naval_commander_role` | COUNTRY, CHARACTER | Add a unit leader role: `{ character = id traits = { } skill = 4 attack_skill = 2 defense_skill = 3 ... }` (army: `planning_skill`, `logistics_skill`; navy: `maneuvering_skill`, `coordination_skill`). 85, 25 and 14 vanilla uses. |
| `remove_unit_leader_role` | COUNTRY, CHARACTER | Removes the unit leader role. The documentation's own example spells it `remove_corps_commander_role`, which no vanilla file uses. 28 uses of the real name. |
| `promote_leader`, `demote_leader` | CHARACTER | General to field marshal and back. `promote_leader = yes` is also the key that makes a new leader take over inside `add_country_leader_role`, which accounts for most of its 929 vanilla uses. |
| `create_corps_commander`, `create_field_marshal`, `create_navy_leader`, `create_country_leader` | COUNTRY | Older direct creation. `create_country_leader` takes `name`, `desc`, `picture`, `expire`, `ideology`, `traits`, and adds the role to an existing character with the same token or name. 36, 4, 3 and 176 uses. |
| `add_country_leader_trait`, `remove_country_leader_trait` | COUNTRY, CHARACTER | `trait_id`, or `{ ideology = x trait = id }` when a character has several leader roles. 274 and 46 uses. |
| `swap_country_leader_traits` | CHARACTER | `{ remove = a add = b ideology = x }`. 84 uses. |
| `add_unit_leader_trait`, `remove_unit_leader_trait`, `add_timed_unit_leader_trait`, `add_random_trait` | CHARACTER | Unit leader traits; the timed form takes `trait` and `days`; `add_random_trait = { a b c }` picks one. 144, 18 and 9 uses for the first, third and fourth. |
| `add_trait`, `remove_trait` | COUNTRY, CHARACTER | `{ character = id trait = id slot = x ideology = y }`; `slot` selects the advisor role, `ideology` the country leader role. |
| `add_skill_level`, `add_attack`, `add_defense`, `add_planning`, `add_logistics`, `add_maneuver`, `add_coordination`, `gain_xp` | CHARACTER | Raise a unit leader skill by the number given; `gain_xp = 5` gives experience and levels the leader up when possible. |
| `set_country_leader_name`, `set_country_leader_portrait`, `set_country_leader_description`, `set_country_leader_ideology` | COUNTRY | Change the current leader. The first three take `{ ideology = x name = "..." }` (or `portrait`, `desc`), where `ideology` can be left out. No tooltip. |
| `set_character_flag`, `clr_character_flag`, `modify_character_flag`, `has_character_flag` | CHARACTER | Character flags. `has_character_flag = { flag = x value < n days > n }`; `has_unit_leader_flag` is deprecated for it. 571 uses of `set_character_flag`. |
| `every_character`, `random_character`, `every_unit_leader`, `every_army_leader`, `every_navy_leader`, `random_unit_leader`, `any_character`, `any_unit_leader` | COUNTRY | Iterate characters; optional `tooltip`, `random_select_amount`, `include_invisible` (default no) and, for the `every_` forms, `display_individual_scopes`. |
| `is_country_leader`, `is_corps_commander`, `is_field_marshal`, `is_navy_leader`, `is_army_leader`, `is_unit_leader`, `is_character = id`, `has_character = id` | CHARACTER / COUNTRY | Role and identity checks (`has_character` is COUNTRY scope, the rest CHARACTER). |
| `has_ideology = sub`, `has_ideology_group = group`, `can_be_country_leader`, `has_country_leader`, `has_country_leader_with_trait`, `has_country_leader_ideology` | CHARACTER / COUNTRY | Does the character hold a leader role for that sub-ideology or group; does the country's leader match. `has_country_leader = { character = id ruling_only = yes }`. |
| `skill`, `attack_skill_level`, `defense_skill_level`, `planning_skill_level`, `logistics_skill_level`, `average_stats`, `has_trait`, `has_ability` | CHARACTER | Unit leader comparisons, for example `attack_skill_level > 5`. |
| `is_assigned`, `is_leading_army`, `is_leading_army_group`, `is_female`, `is_exiled_leader`, `is_promoted_from_unit` | CHARACTER | Further unit leader checks. |
| `set_faction_leader` | COUNTRY | Makes the scoped country leader of its faction (a country effect, not a character one). |

`promote_officer_to_general` has 1 vanilla use. The documentation also lists `party_leader`, `set_leader_name`, `set_leader_portrait`, `replace_unit_leader_trait` and `add_max_trait`, but no vanilla file uses them. [docs] `documentation/effects_documentation.md`; the zero counts are [vanilla-confirmed 1.20.3].
<!-- kit:end id="char-effects-reference" -->

<!-- kit:begin id="char-generate-character-vanilla" at="section:the-special-case-of-generate_character" -->
`generate_character` in 1.20.3. Syntax: [docs] `documentation/effects_documentation.md`; counts: [vanilla-confirmed 1.20.3] `history/general/`.

- `token_base` is the only mandatory key. The character token is `token_base`; an advisor idea token is `token_base_<idea_token>`, or `token_base_<slot>` when `idea_token` is left out. `name` is optional (a random name when missing), and the rest is written like a character definition.
- All 128 vanilla uses sit in two files in `history/general/` (`generic_advisors.txt` 53, `spain_shared_advisors.txt` 75), none elsewhere. Vanilla builds its generic ideology advisors this way, for example `token_base = generic_communist_revolutionary` with `advisor = { slot = political_advisor traits = { communist_revolutionary } }` and the portrait `GFX_idea_generic_communist_revolutionary`.
- `generate_scientist_character` creates and recruits a scientist (`portrait`, `portrait_tag_override`, `gender`, `skills`, `traits`; all optional). 3 vanilla uses. [docs] `documentation/effects_documentation.md`
<!-- kit:end id="char-generate-character-vanilla" -->

<!-- kit:begin id="char-country-leader-traits-vanilla" at="section:country-leader-traits" -->
`command_cap` is not a game key. It appears in no vanilla file, in no documentation and not in `hoi4.exe`, so the wiki's `command_cap = @tier1` line and the example above do nothing useful. Vanilla traits use two keys instead: `command_power = <cost>` (162 traits), which is the command power price of the advisor, and `command_cap_increase = <amount>` (163 traits), which raises the command power cap. Both take values from constants at the top of `common/country_leader/00_traits.txt`: `@tier1_cp_cost`, `@tier2_cp_cost`, `@tier3_cp_cost` (all 0 in 1.20.3) and `@tier1_cp_cap_increase`, `@tier2_cp_cap_increase`, `@tier3_cp_cap_increase` (10, 20, 30). [vanilla-confirmed 1.20.3] `common/country_leader/00_traits.txt`. That `command_power` is a price is inferred from the vanilla AI weight `command_power < @tier1_cp_cost` giving factor 0. [unverified]

Country leader traits in vanilla, counted over 2,189 traits in `common/country_leader/00_traits.txt`, `goe_traits.txt`, `taog_traits.txt` and `toa_traits.txt`. All counts: [vanilla-confirmed 1.20.3] `common/country_leader/`.

- `random = no` is set on 1,850 traits and `random = yes` on 24. `sprite` is set on 1,611 traits and goes up to 18, matching `noOfFrames = 18` for `GFX_idea_traits_strip` in `interface/ideas.gfx`. `ai_will_do` is on 712 traits.
- `equipment_bonus` (68), `targeted_modifier` (10), `hidden_modifier` (15) and `custom_modifier_tooltip` (78) appear directly in traits. `research_bonus` and `rule` appear in none, as the wiki says.
- Ideology booster traits such as `communist_revolutionary`, `democratic_reformer` and `fascist_demagogue` use `random = no`, `sprite = 13` and `<group>_drift = 0.1`. The `_booster` suffix in the [Ideology modding](ideology_modding.md#political-advisor) template is not a vanilla naming convention (0 vanilla uses).
- Trait ids are exact. `conservative_nationalist` is a country leader trait (defined once in `common/country_leader/00_traits.txt`), but `nationalist` is defined in no country leader, unit leader or scientist trait file and appears in no vanilla script as a trait. [vanilla-confirmed 1.20.3] What the game does with an undefined trait id in `traits = { }` is [unverified]; check every id against these folders before use.
<!-- kit:end id="char-country-leader-traits-vanilla" -->

<!-- kit:begin id="char-unit-leader-traits-vanilla" at="section:unit-leader-traits" -->
Unit leader traits in vanilla: 196 traits in six `leader_traits` blocks across the `common/unit_leader/` files (`00_traits.txt`, `ETH_traits.txt`, `JAP_traits.txt`, `NSB_traits.txt`, `SIA_traits.txt`, `SWE_traits.txt`). `type` values used: `navy` 62, `land` 42, `all` 42, `corps_commander` 37, `operative` 12, `field_marshal` 10. `trait_type` values used: `personality_trait` 96, `assignable_trait` 46, `status_trait` 15, `basic_terrain_trait` 12, `basic_trait` 8, `assignable_terrain_trait` 2, `exile` 1, which is the full list the wiki gives. [vanilla-confirmed 1.20.3] `common/unit_leader/`.

The same folder also holds the skill-level definitions covered under "Unit leaders", and the head of `common/unit_leader/00_traits.txt` is a comment that documents the trait format. [vanilla-confirmed 1.20.3] `common/unit_leader/00_traits.txt`.
<!-- kit:end id="char-unit-leader-traits-vanilla" -->

<!-- kit:begin id="char-trait-general-extras" at="section:general-arguments" -->
Trait keys that vanilla uses but the tables on this page omit. All rows: [vanilla-confirmed 1.20.3] `common/unit_leader/00_traits.txt` (counts over 196 traits).

| Key | Uses | Notes |
| --- | --- | --- |
| `country_trigger` | 5 | Trigger block with country-scope triggers (`has_idea = ...`), used to gate officer traits such as `submarine_officer` on the absence of academy spirits. |
| `allowed_ship_equipments` | 5 | List of ship hull ids, for example `ship_hull_submarine`, that the trait applies to. |
| `leader_default_proximity_offset` | 2 | Integer on `trait_cautious` (1) and `trait_reckless` (-1). |
| `any_parent`, `all_parents`, `parent` | 41, 0, 1 | See the correction under "Selection". |
<!-- kit:end id="char-trait-general-extras" -->

<!-- kit:begin id="char-trait-selection-correction" at="section:selection" -->
The parent syntax in the table above differs from the vanilla format. The comment at the top of `common/unit_leader/00_traits.txt` documents it as a block: `parent = { traits = { a b c } num_parents_needed = 1 }`, which can be repeated, plus two shorthands: `any_parent = { a b c }` (one of them is enough) and `all_parents = { a b c }` (every one is needed). Vanilla uses `any_parent` in 41 traits and the block `parent` once (with `num_parents_needed = 2`); `all_parents` and a plain `parent = trait_id` appear nowhere. `hoi4.exe` has the validation message "num_parents_needed is superior to the number of parents". The wiki's `parent = my_trait` with a separate `num_parents_needed` is [unverified]; write the vanilla form. [vanilla-confirmed 1.20.3] `common/unit_leader/00_traits.txt`; the message is [unverified] (executable string only).
<!-- kit:end id="char-trait-selection-correction" -->
