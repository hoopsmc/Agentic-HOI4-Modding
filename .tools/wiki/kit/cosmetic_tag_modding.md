# Cosmetic tag modding

<!-- kit:begin id="review" build="1.20.3.0" checked="2026-12-31" revision="67378" sources="common/countries/cosmetic.txt localisation/english/countries_cosmetic_l_english.yml gfx/flags/ common/names/ portraits/ gfx/entities/ common/autonomous_states/ common/on_actions/_documentation.md documentation/effects_documentation.md documentation/triggers_documentation.md" -->
**Re-checked on 1.20.3 (2026-12-31).** By script: `common/countries/cosmetic.txt`, the cosmetic localisation file, `gfx/flags/`, names, portraits, `gfx/entities/`, every vanilla use of the three cosmetic effects and triggers, and their documentation.
Changed: all moved counts.
Not checked: wiki prose not verified line by line, how the game ranks flag and name variants, the entity pattern. Game-tested claims are from 1.19.4.1. Single-file examples and citations were spot-checked, not all re-opened, although their tags carry 1.20.3.
<!-- kit:end id="review" -->

<!-- kit:begin id="cosmetic-flag-vanilla" at="section:flag" -->
Checks of the flag rules against `gfx/flags/`. All items: [vanilla-confirmed 1.20.3] `gfx/flags/`, `common/countries/cosmetic.txt`.

- The three sizes and the format hold: a sampled cosmetic flag (`RAJ_UK.tga`) is a 32-bit uncompressed TGA of 82x52 pixels in `gfx/flags/`, 41x26 in `gfx/flags/medium/` and 10x7 in `gfx/flags/small/`. The folders are only `medium` and `small`.
- File names follow `TAG.tga` and `TAG_<group>.tga` where `<group>` is one of `democratic`, `communism`, `fascism`, `neutrality` (for example `MAL_UK_democratic.tga`). Of the 392 distinct tags in `cosmetic.txt`, 92 have a plain `TAG.tga`, 197 have at least one group flag and 119 have no flag file at all, so they only change name, colour or the other cosmetic parts.
<!-- kit:end id="cosmetic-flag-vanilla" -->

<!-- kit:begin id="cosmetic-colour-vanilla" at="section:map-colour" -->
`common/countries/cosmetic.txt` has 393 entries (392 distinct ids; `SOV_ROME` is defined twice) and every one sets both `color` and `color_ui`. `color` is written with `rgb` in 391 entries and `hsv` in 2; `color_ui` with `rgb` in 392 and `hsv` in 1. An entry is optional: vanilla sets 197 cosmetic tag ids that have no entry in the file. [vanilla-confirmed 1.20.3] `common/countries/cosmetic.txt`, and every vanilla `set_cosmetic_tag` call.
<!-- kit:end id="cosmetic-colour-vanilla" -->

<!-- kit:begin id="cosmetic-localisation-vanilla" at="section:localisation" -->
Key shapes in the vanilla cosmetic localisation file, `localisation/english/countries_cosmetic_l_english.yml` (UTF-8 with BOM, `l_english:` header). The file mixes cosmetic tags and ordinary country tags; the counts below cover only keys whose tag is a cosmetic id (an id from `cosmetic.txt` or one set by script that is not a plain 3-letter tag): 2,597 keys in the first four shapes below. Counts and examples: [vanilla-confirmed 1.20.3] `localisation/english/countries_cosmetic_l_english.yml`.

| Shape | Keys | Example |
| --- | --- | --- |
| `<TAG>`, `<TAG>_DEF`, `<TAG>_ADJ` | 686 | `INS_HOL`, `INS_HOL_DEF`, `INS_JAP_ADJ` |
| `<TAG>_<group>` with optional `_DEF` or `_ADJ` | 1,802 | `RAJ_UK_democratic`, `RAJ_UK_democratic_DEF` |
| `<TAG>_autonomy_<autonomy id>` with optional `_DEF` or `_ADJ` | 106 | `INS_HOL_autonomy_dominion`, `INS_HOL_autonomy_dominion_DEF` |
| `<TAG>_subject` | 3 | `RAJ_UK_subject` |
| `<TAG>_<group>_autonomy_<autonomy id>` with optional suffix | 12 | `UKR_SOV_communism_autonomy_dominion` |
| `<TAG>_<overlord tag>_<group>_subject` or `<TAG>_<overlord tag>_subject`, optional suffix | 34 | `turkestan_united_SOV_communism_subject`, `dalmatia_YUG_subject` |

- `<group>` is one of the four ideology groups (`democratic`, `communism`, `fascism`, `neutrality`). The file has no key that adds a sub-ideology type such as `despotism` to a cosmetic tag, so the wiki's `COSMETICTAG_despotism_subject` has no vanilla precedent. [vanilla-confirmed 1.20.3] `localisation/english/countries_cosmetic_l_english.yml`: of 3,265 keys, none has a type id of `common/ideologies/00_ideologies.txt` in the ideology slot. The only hits, `SPR_POR_anarchism_*` and `ARG_marxism`, are part of the cosmetic id.
- `<autonomy id>` is the `id` of an autonomy state in `common/autonomous_states/`, written with its `autonomy_` prefix, for example `autonomy_dominion` or `autonomy_puppet`.
- Cosmetic ids need not be 3 letters or upper case: the file has keys such as `turkestan_united_...` and `FRA_THIRD_EMPIRE_def`. 90 cosmetic keys end in a lower-case `_def` or `_adj` (for example `USA_wallis_simpson_neutrality_def`) next to the upper-case `_DEF` and `_ADJ` forms, and none of the 90 has an upper-case twin. [vanilla-confirmed 1.20.3] `localisation/english/countries_cosmetic_l_english.yml`. Write `_DEF` and `_ADJ` in upper case. The lower-case keys are read all the same. SPR first gave GetName "Spain", GetNameDef "Spain" and GetAdjective "Spanish". After `set_politics = { ruling_party = neutrality }` and `set_cosmetic_tag = SPR_anarchist_spain` it gave "Regional Defense Council of Aragón", "the Regional Defense Council of Aragón" and "Aragonese Anarchist", from the lower-case keys `SPR_anarchist_spain_neutrality_def` and `_adj`, which have no upper-case twin. [game-tested 1.19.4.1] HOI4 Live Tools run, 2026-11-02, name getters logged with the `log` effect.
- Keys can reuse others with `$KEY$`, for example `INS_HOL_FLAG_autonomy_dominion: "$INS_HOL_autonomy_dominion$"`, and use the tokens `$OVERLORDADJ$` (`RAJ_UK_subject: "$OVERLORDADJ$ Raj"`) and `$NONIDEOLOGY$`. `INS_HOL_FLAG` is a separate entry in `cosmetic.txt` with the same colours as `INS_HOL`, and its names point back to `INS_HOL`.
<!-- kit:end id="cosmetic-localisation-vanilla" -->

<!-- kit:begin id="cosmetic-other-vanilla" at="section:other-changes" -->
What vanilla does with the three minor uses. The placeholder ids `COSMETICTAG` and `EUROPEAN_COSMETIC_TAG` are not vanilla names; use a real id. All items: [vanilla-confirmed 1.20.3] `common/names/00_names.txt`, `portraits/00_portraits.txt`, `portraits/998_scientist_portraits.txt`, `gfx/entities/`.

- Names: of the cosmetic ids that are not also country tags, only `RAJ_UK` and `MAL_UK` have an entry in `common/names/00_names.txt`.
- Portraits: `RAJ_UK`, `MAL_UK`, `INS_HOL` and `SAF_COM` have top-level entries in `portraits/00_portraits.txt` and in `portraits/998_scientist_portraits.txt`, next to the real tag entries (`GER`, `ENG`, ...). The file also has `default` and `continent` blocks.
- Entities: no `.asset` file in `gfx/entities/` defines an entity whose name starts with a cosmetic tag id, so the wiki's `COSMETICTAG_artillery_entity` pattern is not exercised by vanilla. [vanilla-confirmed 1.20.3] `gfx/entities/` (5,614 `name` values checked against all 392 ids in `common/countries/cosmetic.txt`). Whether the game uses such an entity is [unverified].
<!-- kit:end id="cosmetic-other-vanilla" -->

<!-- kit:begin id="cosmetic-effects-vanilla" at="section:application" -->
Scopes, forms and use of the cosmetic tag effects and trigger. Scope and syntax: [docs] `documentation/effects_documentation.md`, `documentation/triggers_documentation.md`. Counts: [vanilla-confirmed 1.20.3] over `common/`, `events/` and `history/`.

| Name | Kind | Scope | Vanilla form and use |
| --- | --- | --- | --- |
| `set_cosmetic_tag` | effect | COUNTRY, no targets | Always `set_cosmetic_tag = ID` (945 uses in 181 files, 571 different ids). |
| `drop_cosmetic_tag` | effect | COUNTRY, no targets | Always `drop_cosmetic_tag = yes` (254 uses in 73 files). The documentation example `INS = { drop_cosmetic_tag }` has no value; write `= yes` as vanilla does. |
| `has_cosmetic_tag` | trigger | COUNTRY | `has_cosmetic_tag = ID`. Almost all of its 97,436 uses are in scripted localisation. |

- Where `set_cosmetic_tag` appears: national focuses 288, events 207, scripted effects 142, decisions 150, on actions 132, `history/countries/` 24, and 2 inside an idea's effect block (`common/ideas/czechoslovakia.txt`), so country history files, idea effects and on actions all accept it.
- `on_ruling_party_change`, `on_government_change`, `on_puppet`, `on_release_as_puppet` and `on_subject_autonomy_level_change` are all listed in the on action documentation, so a cosmetic tag can be tied to an ideology change, a puppeting or a change of autonomy level. [docs] `common/on_actions/_documentation.md`
- Since it takes a bare id, the scope the effect runs in decides which country gets the tag; wrap it in `TAG = { set_cosmetic_tag = ID }` when you are not already in that country's scope. [docs] `documentation/effects_documentation.md`
- Of the ids vanilla sets, 197 are not listed in `common/countries/cosmetic.txt`, and 18 ids listed there are never set by vanilla script. [vanilla-confirmed 1.20.3] `common/countries/cosmetic.txt`.
<!-- kit:end id="cosmetic-effects-vanilla" -->
