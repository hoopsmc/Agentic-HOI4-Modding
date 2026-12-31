# Font modding

<!-- kit:begin id="review" build="1.20.3.0" checked="2026-12-31" revision="72880" sources="interface/core.gfx interface/chatfonts.gfx interface/fonts.gfx interface/load_screen_font.gfx interface/core_bare_minimum.gfx gfx/fonts/truetype_fonts.font localisation/languages.yml" -->
**1.20.3 review (2026-12-31).** 1.20.3 replaced the bitmap fonts with TrueType fonts, so the older kit blocks were removed and rewritten from the five `interface/*.gfx` files, `gfx/fonts/`, `localisation/languages.yml` and strings in `hoi4.exe`.
Not checked: anything in game, including whether a mod's `bitmapfont` still loads; the BMFont steps of the wiki prose.
<!-- kit:end id="review" -->

<!-- kit:begin id="font-truetype" at="top" -->
**On 1.20.3 the game's fonts are TrueType fonts. The BMFont, bitmap, `.fnt` and kerning instructions on this page describe the old system, which vanilla no longer uses.**

- No vanilla `.gfx` file has a `bitmapfont` or `bitmapfont_override` block, and `gfx/fonts/` holds no `.fnt` or font bitmap. There are 45 `truetypefont` entries in five `interface/*.gfx` files, 38 of them in `core.gfx`. [vanilla-confirmed 1.20.3] `interface/*.gfx`, `gfx/fonts/`
- A mod entry that points at an old vanilla bitmap such as `gfx/fonts/hoi_18` now points at a missing file, so a copied `interface/core.gfx` or font file from an older version has to be redone. [vanilla-confirmed 1.20.3] `gfx/fonts/`
- `hoi4.exe` still contains the `bitmapfont` and `bitmapfont_override` tokens. Whether a mod shipping its own `.fnt` and bitmaps still works is not tested. (executable string) [unverified] `hoi4.exe`
- `interface/core_chinese.gfx` and `interface/core_korean.gfx` do not exist, and `gfx/fonts/` has no `chinese/`, `japanese/` or `korean/` folder. [vanilla-confirmed 1.20.3] `interface/`, `gfx/fonts/`
<!-- kit:end id="font-truetype" -->

<!-- kit:begin id="font-define-truetype" at="section:defining-bitmaps" -->
How vanilla defines a font now. The font files are grouped into a named family in `gfx/fonts/truetype_fonts.font`:

```text
fontfiles = {
	name = "ubuntu_medium"
	group = {
		languages = { "l_english" "l_french" }
		files = {
			"gfx/fonts/ubuntu/Ubuntu-Medium.ttf"
		}
	}
}
```

A `truetypefont` in an `interface/*.gfx` file then names the family in `fontfiles` (a single string, not a list of paths):

```text
bitmapfonts = {
	truetypefont = {
		name = "Main_16"
		fontfiles = "eb_garamond_bold"
		size = 14
		line_height = 16
		baseline = 12
		color = 0xffffffff
		language_override = {
			languages = { "l_japanese" "l_simp_chinese" }
			size = 15
			hinting = none
		}
	}
}
```

The first example shortens the language list; the second is the vanilla entry without its comments. [vanilla-confirmed 1.20.3] `gfx/fonts/truetype_fonts.font`, `interface/core.gfx`

- There are 12 families. Each lists `.ttf` or `.otf` files per language in `group` blocks, and several files in one group act as a list, for example a Japanese font followed by the Latin one. [vanilla-confirmed 1.20.3] `gfx/fonts/truetype_fonts.font`
- All 45 entries set `name`, `fontfiles`, `size`, `line_height`, `baseline` and `color`. Optional keys in use: `textcolors`, `hinting` (`none`, `native`, `light`), `antialias`, `embolden`, `supersample`, `linear_advances`, `color_pages`, `cursor_offset`, `border_color`, `outline`, `shadow`, `gradient`, `opacity`. [vanilla-confirmed 1.20.3] `interface/*.gfx`
- `.gui` files still pick a font with `font = "<name>"`, every name they use has a `truetypefont`, and the map font is still `tahoma_60`. The global `textcolors` block still sits inside `bitmapfonts` in `core.gfx`. [vanilla-confirmed 1.20.3] `interface/core.gfx`, `interface/*.gui`
- A mod can put its own family in a `.font` file in `gfx/fonts/` and its own `truetypefont` in a new `interface/*.gfx`. The engine has an error for a family registered twice, so give it a new name. (executable string; loading of extra `.font` files and replacing a vanilla font by name are not tested) [unverified] `hoi4.exe`
<!-- kit:end id="font-define-truetype" -->

<!-- kit:begin id="font-language-override" at="section:overriding-bitmaps" -->
Per-language changes are now `language_override` blocks inside the `truetypefont`, not separate `bitmapfont_override` entries. There is no `code_chinese.gfx` or `core_chinese.gfx` to copy.

- Keys used inside it: `languages`, `size`, `spacing`, `line_height`, `baseline`, `hinting`, `antialias`, `embolden`, `supersample`, `linear_advances`, `fontfiles` (once, for `l_russian` and `l_polish`) and `effects` with `outline`, `shadow`, `gradient`, `opacity`. [vanilla-confirmed 1.20.3] `interface/*.gfx`
- Which files a language draws with is set mainly by the `group` blocks of the family. A family with no files for the active language falls back to another group and the game logs it. [vanilla-confirmed 1.20.3] `gfx/fonts/truetype_fonts.font`; the fallback is from an executable string [unverified] `hoi4.exe`
- The language codes are the keys of `localisation/languages.yml`: `l_english`, `l_braz_por`, `l_french`, `l_german`, `l_polish`, `l_russian`, `l_spanish`, `l_japanese`, `l_simp_chinese`, `l_korean`. [vanilla-confirmed 1.20.3] `localisation/languages.yml`
<!-- kit:end id="font-language-override" -->
