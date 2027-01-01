#!/usr/bin/env python3
"""Titles, sentences and openings that a mod's localisation uses more than once.

A report for the writer, not a check: it never fails a run, and `check.py` does not run it. It reads every
`localisation/**/*.yml` of one language, takes one text per key (a file under `replace/` wins over the
others, so an override is not a repeat), takes out colours, icons and line breaks, and treats `[...]` and
`$key$` as one word each without opening them. Then it makes three lists, worst first:

1. titles      the same title on two or more objects. Event titles (`.t`, `.title`) come first, then
               other titles (`_title`, `_name`, or a key that has a `_desc`), then short texts in title
               case without a full stop. Titles that hold `[...]` or `$key$` come after written-out ones.
2. sentences   the same whole sentence of at least six words in two or more texts. Entries marked `near`
               differ only in a name or a number. Lines only tooltips use come last, marked `tooltip`.
3. openings    the same first five words on at least four descriptions, heading lines skipped.

A tooltip key ends in `_tt`, `_tip` or `_tooltip` or is named as a tooltip by a script; it is no title
and no description. So is a custom cost text, a flag a script checks and a scripted trigger's name. Not
counted at all: music track names in the title list, the forms of one country, ideology or party name (`TAG`,
`TAG_DEF`, `TAG_fascism_ADJ`, `x_title` beside `x_name`), a state, victory point or region that shares its
name with another kind of key, and lines that end in a colon.

Wanted repeats go into `docs/mod/repeated-texts-allowed.txt` of the mod, one per line with the reason:

	You will pay for this.        # the villain's catchphrase
	Requires at least * of *      # requirement lines are worded alike on purpose
	key:my_mod_rumour.*           # the rumour events share their opening on purpose

A line is compared without case and punctuation, `*` stands for any text, and `key:` names keys instead of
text. A line that matches a text removes that text from the lists.

Usage:
	python -B .tools/audits/repeated_texts.py                       # the whole mod, English, top 20 of each list
	python -B .tools/audits/repeated_texts.py --top 50 --json .tmp/repeats.json
	python -B .tools/audits/repeated_texts.py --language german
	python -B .tools/audits/repeated_texts.py --since HEAD~3        # only repeats that touch texts new or changed since
	python -B .tools/audits/repeated_texts.py --paths localisation/english/new_l_english.yml   # or that touch these files
	python -B .tools/audits/repeated_texts.py --root path/to/mod

Exit status: 0 after a report, 2 when there is nothing to read or `--since` cannot be resolved.
"""

from __future__ import annotations

import argparse
import fnmatch
import functools
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any, Dict, Iterable, List, NamedTuple, Optional, Sequence, Set, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # .tools, for the shared lib package
from lib.localisation import entries, read_text
from lib.report import PathFilter, requested_paths

REPO_ROOT = Path(__file__).resolve().parents[2]
ALLOWED = "docs/mod/repeated-texts-allowed.txt"
MIN_SENTENCE_WORDS = 6
OPENING_WORDS = 5
MIN_OPENINGS = 4
SHORT_TITLE_WORDS = 8
HEADING_WORDS = 5
MIN_SKELETON_WORDS = 5

COLOUR = re.compile(r"§.")
LABEL = re.compile(r"(^|\\n)(§[^§!][^§]*§!)[ \t]{2,}")  # a coloured lead-in, set off by two spaces, is a heading
ICON = re.compile(r"£\w+(?:\|\d+)?|@[A-Z][A-Z0-9]{2}\b")
VARIABLE = re.compile(r"\$([^$|\s]*)(?:\|[^$]*)?\$")
COMMAND = re.compile(r"\[[^\[\]]*\]")
BREAK = re.compile(r"\\n|\\t")
SENTENCE_END = re.compile(r"(?<=[.!?…])[\"'”’)]*\s+(?=[\"'“‘(]*[A-ZÀ-ÞА-Я0-9⟨])")
WORD = re.compile(r"⟨[^⟩]*⟩|\w+(?:['’\-]\w+)*")
ORDINAL = re.compile(r"^\d+(st|nd|rd|th)?$")
NUMBER_WORDS = frozenset(("one two three four five six seven eight nine ten eleven twelve twenty thirty forty fifty "
	"sixty seventy eighty ninety hundred thousand").split())
EVENT_TITLE = re.compile(r"\.(t|title)(\.[a-z0-9]{1,3}|\d+|_[a-z0-9])?$")
TITLE_KEY = re.compile(r"(_title|_name|_NAME|\.name)$")
TOOLTIP_KEY = re.compile(r"[_.](tt|tip|tooltip)(_?\d+)?$", re.I)
SCRIPT_TOOLTIP = re.compile(r"\b(?:custom_effect_tooltip|custom_override_tooltip|tooltip)\s*=\s*\"?([\w.\-]+)")
COST_TEXT = re.compile(r"\bcustom_cost_text\s*=\s*\"?([\w.\-]+)")
FLAG_CHECK = re.compile(r"\bhas_(?:country|global|state)_flag\s*=\s*\"?([\w.\-]+)")
DEFINITION = re.compile(r"^(\w+)\s*=\s*\{", re.M)
SCRIPTED_PART = re.compile(r"\blocalization_key\s*=\s*\"?([\w.\-]+)")
MUSIC_TRACK = re.compile(r"\b(?:song|name)\s*=\s*\"([\w.\-]+)\"")
DESC_KEY = re.compile(r"(\.d|\.desc|_desc|_DESC|_description)(\.?\d+|_?[a-z])?$")
PLACE_KEY = re.compile(r"^(STATE|VICTORY_POINTS|STRATEGICREGION|SUPPLYAREA)_")
BASE_IDEOLOGIES = ("fascism", "democratic", "communism", "neutrality")
TIERS = {"event title": 0, "title": 1, "short text": 2}


class Text(NamedTuple):
	key: str
	path: str
	line: int
	raw: str
	plain: str  # the text without codes, `\n` kept as real line breaks


# --- reading -------------------------------------------------------------------------------------

def plain_text(value: str) -> str:
	value = LABEL.sub(r"\1\2\\n", value.replace('\\"', '"').replace("$$", "USD"))
	value = BREAK.sub("\n", value)
	value = COLOUR.sub("", ICON.sub(" ", value))
	value = VARIABLE.sub(lambda match: f"⟨${match.group(1)}⟩", value)
	while True:  # `[...]` may nest
		value, changed = COMMAND.subn("⟨⟩", value)
		if not changed:
			break
	return "\n".join(" ".join(line.split()) for line in value.split("\n")).strip()


def language_files(root: Path, language: str) -> List[Path]:
	"""The language's `.yml` files, overrides (`replace/`) first, then in path order."""
	folder = root / "localisation"
	suffix = f"_l_{language}.yml"
	found = [path for path in folder.rglob("*.yml") if path.name.lower().endswith(suffix)]
	return sorted(found, key=lambda path: ("replace" not in path.relative_to(folder).parts[:-1], path.as_posix().lower()))


def read_all(paths: Sequence[Path]) -> Iterable[Tuple[Path, str]]:
	"""The files' text, opened side by side: a large mod has thousands, and each first opening waits on the disk."""
	with ThreadPoolExecutor(max_workers=16) as pool:
		yield from zip(paths, pool.map(read_text, paths))


def read_mod(root: Path, language: str) -> Dict[str, Text]:
	texts: Dict[str, Text] = {}
	for path, content in read_all(language_files(root, language)):
		relative = path.relative_to(root).as_posix()
		for entry in entries(content):
			if entry.key not in texts:
				texts[entry.key] = Text(entry.key, relative, entry.line, entry.value, plain_text(entry.value))
	return texts


# --- words ---------------------------------------------------------------------------------------

@functools.lru_cache(maxsize=None)  # each sentence is read by several lists
def words(text: str) -> Tuple[str, ...]:
	return tuple(WORD.findall(text))


def real(tokens: Iterable[str]) -> int:
	"""Words that are written out, not `[...]` or `$key$`."""
	return sum(1 for token in tokens if not token.startswith("⟨"))


def norm(text: str) -> str:
	return " ".join(token.lower().replace("’", "'") for token in words(text))


@functools.lru_cache(maxsize=None)
def sentences(plain: str) -> Tuple[str, ...]:
	found: List[str] = []
	for line in plain.split("\n"):
		found += [part.strip() for part in SENTENCE_END.split(line) if part.strip()]
	return tuple(found)


def name_words(texts: Iterable[Text]) -> Set[str]:
	"""Words the mod writes with a capital inside a sentence and almost never without: its names."""
	capital: Counter[str] = Counter()
	lower: Counter[str] = Counter()
	for text in texts:
		for sentence in sentences(text.plain):
			tokens = words(sentence)
			if len(tokens) < MIN_SENTENCE_WORDS or sum(token[0].isupper() for token in tokens) * 2 > len(tokens):
				continue  # a heading in title case says nothing about which words are names
			for token in tokens[1:]:
				(capital if token[0].isupper() else lower)[token.lower()] += 1
	return {word for word, count in capital.items() if word != "i" and count > 4 * lower[word]}


def skeleton(sentence: str, names: Set[str]) -> str:
	"""The sentence with every run of names, numbers and placeholders as one `_`."""
	out: List[str] = []
	tokens = words(sentence)
	fixed = 0
	for token in tokens:
		low = token.lower()
		bare = low[:-2] if low.endswith(("'s", "’s")) else low
		if token[0] == "⟨" or low in NUMBER_WORDS or (low[0].isdigit() and ORDINAL.match(low)) or bare in names:
			if not out or out[-1] != "_":
				out.append("_")
		else:
			out.append(low)
			fixed += 1
	return " ".join(out) if MIN_SKELETON_WORDS <= fixed < len(tokens) else ""


# --- which keys are one thing ---------------------------------------------------------------------

def ideologies(root: Path) -> Tuple[str, ...]:
	"""The four base-game groups plus the groups and sub-ideologies the mod defines."""
	found = set(BASE_IDEOLOGIES)
	for path in (root / "common" / "ideologies").glob("*.txt"):
		found.update(re.findall(r"^\s{0,8}(\w+)\s*=\s*\{", re.sub(r"#.*", "", read_text(path)), re.M))
	found -= {"ideologies", "types", "modifiers", "faction_modifiers", "color", "rules", "dynamic_faction_names", "ai_democratic"}
	return tuple(sorted(found, key=len, reverse=True))


@functools.lru_cache(maxsize=None)
def name_forms(groups: Tuple[str, ...]) -> "re.Pattern[str]":
	return re.compile(r"(_(DEF|ADJ|def|adj|party_long|party|noun|short|long|title|name|NAME|ON|OFF|adv|advisor|tt|tooltip)|_(" + "|".join(map(re.escape, groups)) + r"))$")


def family_of(key: str, groups: Tuple[str, ...]) -> str:
	"""One stem for the forms the game reads of one name: `TAG`, `TAG_DEF`, `TAG_fascism_party_long`."""
	form = name_forms(groups)
	previous = ""
	while previous != key:
		previous, key = key, form.sub("", key)
	return key.lower()


def distinct(keys: Sequence[str], groups: Tuple[str, ...]) -> int:
	"""How many different objects these keys are. A place that shares its name with a key of another kind counts once."""
	places: Dict[str, Set[str]] = defaultdict(set)
	others: Set[str] = set()
	present = set(keys)
	for key in keys:
		base = re.sub(r"_\d+$", "", key)
		if base in present:  # an equipment archetype and its first model, `x` and `x_1`
			key = base
		match = PLACE_KEY.match(key)
		if match:
			places[match.group(1)].add(key)
		else:
			others.add(family_of(key, groups))
	return max(len(others), max((len(found) for found in places.values()), default=0))


def script_keys(root: Path) -> Tuple[Set[str], Set[str], Set[str]]:
	"""From the mod's scripts: keys shown as a tooltip or requirement line, keys scripted localisation puts
	into other texts, and music track names."""
	tooltips: Set[str] = set()
	parts: Set[str] = set()
	for folder in ("common", "events"):
		for path, code in read_all(list((root / folder).rglob("*.txt"))):
			# most script files name no text at all; looking for the word first keeps a large mod fast
			if not (path.parent.name in ("scripted_triggers", "scripted_localisation")
					or any(word in code for word in ("tooltip", "_flag", "custom_cost_text"))):
				continue
			code = re.sub(r"#.*", "", code)
			if "tooltip" in code:
				tooltips.update(SCRIPT_TOOLTIP.findall(code))
			if "_flag" in code:
				tooltips.update(FLAG_CHECK.findall(code))
			if "custom_cost_text" in code:
				for key in COST_TEXT.findall(code):
					tooltips.update((key, f"{key}_blocked", f"{key}_tooltip"))
			if path.parent.name == "scripted_triggers":
				tooltips.update(DEFINITION.findall(code))
			if path.parent.name == "scripted_localisation":
				parts.update(SCRIPTED_PART.findall(code))
	tracks: Set[str] = set()
	for path in (root / "music").rglob("*"):
		if path.suffix.lower() in (".asset", ".txt"):
			tracks.update(MUSIC_TRACK.findall(read_text(path)))
	return tooltips, parts, tracks


def is_tooltip(text: Text, named: Set[str]) -> bool:
	return bool(TOOLTIP_KEY.search(text.key)) or text.key in named


def has_description(key: str, keys: Set[str]) -> bool:
	"""A focus, decision, idea or category: its name is a key and its description is `<key>_desc`."""
	return f"{key}_desc" in keys or f"{key}.d" in keys


def title_cased(tokens: Sequence[str]) -> bool:
	written = [token for token in tokens if not token.startswith("⟨")]
	return sum(token[0].isupper() or token[0].isdigit() for token in written) * 5 >= len(written) * 3


def title_tier(text: Text, keys: Set[str], parts: Set[str]) -> str:
	if not text.plain or "\n" in text.plain or text.plain.endswith(":"):
		return ""
	tokens = words(text.plain)
	if not real(tokens) or DESC_KEY.search(text.key):
		return ""
	if EVENT_TITLE.search(text.key):
		return "event title"
	if TITLE_KEY.search(text.key) or has_description(text.key, keys):
		return "title"
	short = len(tokens) <= SHORT_TITLE_WORDS and not text.plain.rstrip('"\'”’)').endswith((".", "!", "?", "…", ",", ";"))
	written = sum(token[0].isalpha() for token in tokens)  # `25 Authority` is a price
	return "short text" if short and written >= 2 and text.key not in parts and title_cased(tokens) else ""


def is_description(text: Text) -> bool:
	"""A `_desc` or `.d` text, or a long text that ends like a sentence."""
	return bool(DESC_KEY.search(text.key)) or (len(words(text.plain)) >= 15 and text.plain.rstrip('"\'”’)').endswith((".", "!", "?", "…")))


def first_prose(plain: str) -> str:
	"""The first sentence that is not a heading line (a few words with no full stop)."""
	for sentence in sentences(plain):
		tokens = words(sentence)
		if len(tokens) >= OPENING_WORDS and real(tokens) >= 3:
			return sentence
		if sentence.endswith((".", "!", "?", "…")):
			break
	return ""


# --- exceptions ----------------------------------------------------------------------------------

class Allowed:
	def __init__(self, path: Path) -> None:
		self.texts: List[str] = []
		self.keys: List[str] = []
		if not path.is_file():
			return
		for line in read_text(path).splitlines():
			entry = re.split(r"(?:^|\s)#", line, maxsplit=1)[0].strip()
			if entry.startswith("key:"):
				self.keys.append(entry[4:].strip())
			elif entry:
				pattern = "*".join(norm(part) for part in entry.split("*"))
				if pattern.strip("* "):
					self.texts.append(pattern.replace("[", "[[]"))

	def text(self, normalised: str) -> bool:
		return any(fnmatch.fnmatchcase(normalised, pattern) for pattern in self.texts)

	def key(self, key: str) -> bool:
		return any(fnmatch.fnmatchcase(key, pattern) for pattern in self.keys)


# --- the three lists -----------------------------------------------------------------------------

Group = Dict[str, Any]
Members = Dict[str, List[Tuple[Text, str]]]  # normalised form -> (text, the words as written)


def readable(text: str) -> str:
	"""`[...]` and `$key$` as the reader of the report knows them."""
	return text.replace("⟨⟩", "[…]").replace("⟨$", "$").replace("⟩", "$")


def group(shown: str, members: Sequence[Tuple[Text, str]], **extra: Any) -> Group:
	return {"text": readable(shown), "count": len(members), **extra,
		"places": [{"key": text.key, "file": text.path, "line": text.line, "text": readable(as_written)} for text, as_written in members]}


def repeated(table: Members, groups: Tuple[str, ...], at_least: int) -> Iterable[Tuple[str, List[Tuple[Text, str]]]]:
	for form, members in table.items():
		if len(members) >= at_least and distinct([text.key for text, _ in members], groups) >= 2:
			yield form, members


def title_list(texts: Sequence[Text], groups: Tuple[str, ...], allowed: Allowed, tooltips: Set[str], parts: Set[str]) -> List[Group]:
	table: Members = defaultdict(list)
	tiers: Dict[str, str] = {}
	keys = {text.key for text in texts}
	for text in texts:
		tier = "" if is_tooltip(text, tooltips) else title_tier(text, keys, parts)
		form = norm(text.plain) if tier else ""
		if form and not allowed.text(form):
			table[form].append((text, text.plain))
			if TIERS[tier] < TIERS.get(tiers.get(form, ""), 9):
				tiers[form] = tier
	found = []
	for form, members in repeated(table, groups, 2):
		events = sum(1 for text, _ in members if EVENT_TITLE.search(text.key))
		# one event title echoed by a log or an achievement is a plain title, two events with one name are worse
		kind = "event title" if events >= 2 else "title" if tiers[form] == "event title" else tiers[form]
		found.append(group(members[0][1], members, kind=kind, events=events, name_varies="⟨" in members[0][1]))
	# a title written out is worse than one that a name in `[...]` or `$key$` tells apart on screen
	return sorted(found, key=lambda g: (g["name_varies"], TIERS[g["kind"]], -g["events"], -g["count"], g["text"]))


def all_tooltips(found: Group, tooltips: Set[str]) -> bool:
	return all(TOOLTIP_KEY.search(place["key"]) or place["key"] in tooltips for place in found["places"])


def sentence_list(texts: Sequence[Text], groups: Tuple[str, ...], allowed: Allowed, names: Set[str], tooltips: Set[str]) -> Tuple[List[Group], int]:
	"""The repeated sentences, prose before tooltip lines, and the number of sentences long enough to be compared."""
	exact: Members = defaultdict(list)
	near: Members = defaultdict(list)
	total = 0
	for text in texts:
		seen: Set[str] = set()
		for sentence in sentences(text.plain):
			sentence = sentence.lstrip("•*- ")
			tokens = words(sentence)
			if real(tokens) < MIN_SENTENCE_WORDS or sentence.endswith(":"):
				continue
			total += 1
			form = norm(sentence)
			if form in seen or allowed.text(form):
				continue
			seen.add(form)
			exact[form].append((text, sentence))
			shape = skeleton(sentence, names)
			if shape:
				near[shape].append((text, sentence))
	found = [group(members[0][1], members, near=False) for _, members in repeated(exact, groups, 2)]
	for _, members in repeated(near, groups, 2):
		forms = {norm(sentence) for _, sentence in members}
		if len(forms) > 1:
			found.append(group(members[0][1], members, near=True))
	for row in found:
		row["tooltip"] = all_tooltips(row, tooltips)
	return sorted(found, key=lambda g: (g["tooltip"], -g["count"], g["near"], -len(g["text"]), g["text"])), total


def opening_list(texts: Sequence[Text], groups: Tuple[str, ...], allowed: Allowed, tooltips: Set[str]) -> List[Group]:
	table: Members = defaultdict(list)
	for text in texts:
		if not is_description(text) or is_tooltip(text, tooltips):
			continue
		sentence = first_prose(text.plain).lstrip("•*- ")
		tokens = words(sentence)[:OPENING_WORDS]
		if len(tokens) < OPENING_WORDS:
			continue
		form = " ".join(token.lower().replace("’", "'") for token in tokens)
		if not allowed.text(form) and not allowed.text(norm(sentence)):
			table[form].append((text, sentence))
	found = []
	for _, members in repeated(table, groups, MIN_OPENINGS):
		shown = " ".join(words(members[0][1])[:OPENING_WORDS])
		found.append(group(shown, members))
	return sorted(found, key=lambda g: (-g["count"], g["text"]))


def analyse(root: Path, language: str = "english", allow: Optional[Path] = None, touched: Optional[Set[str]] = None) -> Dict[str, Any]:
	"""The whole report. With `touched`, only groups that hold one of those keys are listed."""
	allowed = Allowed(allow or root / ALLOWED)
	everything = read_mod(root, language)
	texts = [text for text in everything.values() if not allowed.key(text.key)]
	groups = ideologies(root)
	tooltips, parts, tracks = script_keys(root)
	titles = title_list([text for text in texts if text.key not in tracks], groups, allowed, tooltips, parts)
	found_sentences, total = sentence_list(texts, groups, allowed, name_words(texts), tooltips)
	openings = opening_list(texts, groups, allowed, tooltips)
	again = sum(found["count"] for found in found_sentences if not found["near"])
	prose = sum(found["count"] for found in found_sentences if not found["near"] and not found["tooltip"])
	lists = {"titles": titles, "sentences": found_sentences, "openings": openings}
	if touched is not None:
		lists = {name: [g for g in rows if any(place["key"] in touched for place in g["places"])] for name, rows in lists.items()}
	return {"language": language, "texts": len(everything), "compared_sentences": total, "repeated_sentences": again,
		"repeated_share": round(again / total, 4) if total else 0.0,
		"repeated_sentences_outside_tooltips": prose, "touched_texts": None if touched is None else len(touched), **lists}


# --- what is new ---------------------------------------------------------------------------------

def git(root: Path, *arguments: str, given: Optional[bytes] = None) -> bytes:
	completed = subprocess.run(["git", "-c", "core.quotepath=off", *arguments], cwd=root, input=given, capture_output=True)
	if completed.returncode != 0:
		raise ValueError(f"git {arguments[0]} failed: {completed.stderr.decode('utf-8', errors='replace').strip()}")
	return completed.stdout


def names(output: bytes) -> List[str]:
	return [name for name in output.decode("utf-8", errors="replace").split("\0") if name]


def contents_at(root: Path, ref: str, paths: Sequence[str]) -> Iterable[str]:
	"""The text each of these files had at `ref`, read by one Git process. A file that did not exist is left out."""
	asked = "".join(f"{ref}:./{path}\n" for path in paths).encode("utf-8")
	output = git(root, "cat-file", "--batch", given=asked)
	start = 0
	while start < len(output):
		end = output.index(b"\n", start)
		header = output[start:end].split()
		start = end + 1
		if header[-1] == b"missing":
			continue
		size = int(header[-1])
		yield output[start:start + size].decode("utf-8-sig", errors="replace")
		start += size + 1


def changed_since(root: Path, ref: str, language: str, texts: Dict[str, Text]) -> Set[str]:
	"""Keys that are new or say something else than at `ref`. A text moved to another file is not new."""
	git(root, "rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}")
	suffix = f"_l_{language}.yml"
	changed = names(git(root, "diff", "--relative", "--no-renames", "--name-only", "-z", ref, "--", "localisation"))
	changed += names(git(root, "ls-files", "--others", "--exclude-standard", "-z", "--", "localisation"))
	files = {path for path in changed if path.lower().endswith(suffix)}
	before: Dict[str, Set[str]] = defaultdict(set)
	for content in contents_at(root, ref, sorted(files)):
		for entry in entries(content):
			before[entry.key].add(entry.value)
	return {key for key, text in texts.items() if text.path in files and text.raw not in before.get(key, set())}


# --- output --------------------------------------------------------------------------------------

def render(report: Dict[str, Any], top: int) -> str:
	lines = [f"repeated texts ({report['language']}): {report['texts']} texts, {report['repeated_sentences']} of "
		f"{report['compared_sentences']} sentences ({report['repeated_share']:.1%}) are written more than once, "
		f"{report['repeated_sentences_outside_tooltips']} of them outside tooltips"]
	if report["touched_texts"] is not None:
		lines.append(f"only repeats that touch the {report['touched_texts']} new or changed texts")
	near = sum(1 for found in report["sentences"] if found["near"])
	headings = (("titles", "Same title"), ("sentences", f"Same sentence ({near} of them near: only a name or number differs)"),
		("openings", "Same opening"))
	for name, heading in headings:
		rows = report[name]
		lines += ["", f"{heading}: {len(rows)}" + (f", worst {top}" if len(rows) > top else "")]
		for number, found in enumerate(rows[:top], 1):
			marks = [found.get("kind", ""), "name varies" if found.get("name_varies") else "",
				"near" if found.get("near") else "", "tooltip" if found.get("tooltip") else ""]
			mark = "".join(f" [{text}]" for text in marks if text)
			lines.append(f"{number:>3}. {found['count']}x{mark} {found['text']}")
			for place in found["places"][:3]:
				lines.append(f"       {place['key']}  {place['file']}:{place['line']}")
			if found["count"] > 3:
				lines.append(f"       and {found['count'] - 3} more")
	lines += ["", f"Rewrite what should not repeat. A wanted repeat goes into {ALLOWED} with its reason."]
	return "\n".join(lines)


def main(argv: Optional[Sequence[str]] = None) -> int:
	parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n")[0])
	parser.add_argument("--root", type=Path, default=REPO_ROOT, help="the mod folder (default: the one that holds .tools)")
	parser.add_argument("--language", default="english", help="the `_l_<language>.yml` files to read (default: english)")
	parser.add_argument("--top", type=int, default=20, help="entries of each list on screen (default: 20)")
	parser.add_argument("--json", type=Path, metavar="FILE", help="write every entry with all its keys and lines to FILE")
	parser.add_argument("--allow", type=Path, metavar="FILE", help=f"the file of wanted repeats (default: {ALLOWED} in the mod)")
	parser.add_argument("--since", metavar="REF", help="only repeats that touch a text new or changed since this Git commit")
	parser.add_argument("--paths", nargs="+", metavar="PATH", help="only repeats that touch a text in these files or folders")
	parser.add_argument("--paths-from", type=Path, metavar="FILE", help="like --paths, reading one path per line from FILE")
	arguments = parser.parse_args(argv)
	if hasattr(sys.stdout, "reconfigure"):
		sys.stdout.reconfigure(encoding="utf-8", errors="replace")
	root = arguments.root.resolve()
	texts = read_mod(root, arguments.language)
	if not texts:
		print(f"repeated texts: no text in {root / 'localisation'} for the language {arguments.language}", file=sys.stderr)
		return 2
	touched: Optional[Set[str]] = None
	try:
		if arguments.since:
			touched = changed_since(root, arguments.since, arguments.language, texts)
		paths = requested_paths(arguments)
		if paths is not None:
			inside = PathFilter([str((root / path).resolve()) if (root / path).exists() else path for path in paths])
			chosen = {key for key, text in texts.items() if inside.matches((root / text.path).resolve().as_posix()) or inside.matches(text.path)}
			touched = chosen | (touched or set())
	except (ValueError, OSError) as error:
		print(f"repeated texts: {error}", file=sys.stderr)
		return 2
	report = analyse(root, arguments.language, arguments.allow, touched)
	print(render(report, arguments.top))
	if arguments.json:
		arguments.json.parent.mkdir(parents=True, exist_ok=True)
		arguments.json.write_text(json.dumps(report, indent=1, ensure_ascii=False), encoding="utf-8")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())
