"""Tests for `.tools/audits/repeated_texts.py`: what counts as a repeated title, sentence or opening, and what does not."""

from __future__ import annotations

import contextlib
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from audits import repeated_texts

MOD = {
	"mod_l_english.yml": {
		"a.1.t": "The §YEmpty§! Chair",
		"a.2.t": "An older wording that the override replaces",
		"XYZ": "Northern League",
		"XYZ_DEF": "Northern League",
		"XYZ_fascism": "Northern League",
		"STATE_7": "Harbour Town",
		"VICTORY_POINTS_70": "Harbour Town",
		"a.1.d": "£pol_power The council of [ROOT.GetName] meets again tonight.\\nNobody in the hall will say who paid.",
		"a.2.d": "The council of [FROM.GetName] meets again tonight. A stranger waits.",
		"a.3.d": "Tessin sends forty wagons of grain to the border. Then silence.",
		"a.4.d": "Varro sends sixty wagons of grain to the border. Then rain.",
		"n.1.desc": "Yesterday Tessin and Varro argued, and the clerks of Tessin blamed Varro.",
		"o.1.d": "Our scouts on the ridge report smoke.",
		"o.2.d": "Our scouts on the ridge report banners.",
		"o.3.d": "Our scouts on the ridge report nothing.",
		"o.4.d": "Our scouts on the ridge report a column.",
		"shared_line": "Supplies run short across every district.",
		"with_tooltip": "$shared_line$",
		"short": "Too few words. Too few words.",
		"short_two": "Too few words.",
		"price": "25 Authority", "price_two": "25 Authority",
	},
	"replace/mod_l_english.yml": {"a.2.t": "The Empty Chair"},
	"mod_l_german.yml": {"a.1.t": "Der Stuhl", "a.2.t": "Der Stuhl"},
}


class RepeatedTextsTest(unittest.TestCase):
	def setUp(self):
		self.folder = tempfile.TemporaryDirectory()
		self.root = Path(self.folder.name)
		for name, rows in MOD.items():
			self.write(name, rows)

	def tearDown(self):
		self.folder.cleanup()

	def write(self, name, rows):
		path = self.root / "localisation" / name
		path.parent.mkdir(parents=True, exist_ok=True)
		language = name.rsplit("_l_", 1)[1][:-4]
		path.write_text(f"l_{language}:\n" + "".join(f' {key}:0 "{value}"\n' for key, value in rows.items()), encoding="utf-8-sig")

	def report(self, **options):
		return repeated_texts.analyse(self.root, **options)

	def keys(self, rows):
		return [sorted(place["key"] for place in row["places"]) for row in rows]

	def run_main(self, *arguments):
		out, err = io.StringIO(), io.StringIO()
		with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
			code = repeated_texts.main(["--root", str(self.root), *arguments])
		return code, out.getvalue() + err.getvalue()

	def test_titles_sentences_and_openings_but_not_the_forms_of_one_name_or_an_override(self):
		report = self.report()
		self.assertEqual(self.keys(report["titles"]), [["a.1.t", "a.2.t"]])
		self.assertEqual(report["titles"][0]["kind"], "event title")
		exact = self.keys(row for row in report["sentences"] if not row["near"])
		self.assertEqual(exact, [["a.1.d", "a.2.d"]], "one text twice, `$key$` and a five-word line are no repeat")
		self.assertEqual(self.keys(row for row in report["sentences"] if row["near"]), [["a.3.d", "a.4.d"]])
		self.assertEqual(self.keys(report["openings"]), [["o.1.d", "o.2.d", "o.3.d", "o.4.d"]])
		self.assertEqual(report["openings"][0]["text"], "Our scouts on the ridge")

	def test_wanted_repeats_tooltip_lines_and_another_language(self):
		allowed = self.root / repeated_texts.ALLOWED
		allowed.parent.mkdir(parents=True)
		allowed.write_text("# wanted\nthe empty chair  # both chairs\nThe council of * meets again tonight. # a ritual\nkey:o.* # one voice\n", encoding="utf-8")
		report = self.report()
		self.assertEqual((report["titles"], report["openings"], [row["near"] for row in report["sentences"]]), ([], [], [True]))
		script = self.root / "common" / "decisions" / "d.txt"
		script.parent.mkdir(parents=True)
		script.write_text("d = { custom_effect_tooltip = a.3.d custom_effect_tooltip = a.4.d }\n", encoding="utf-8")
		self.assertTrue(self.report()["sentences"][0]["tooltip"])
		self.assertEqual(self.keys(self.report(language="german")["titles"]), [["a.1.t", "a.2.t"]])

	def test_since_shows_only_what_a_new_batch_repeats_and_never_fails_the_run(self):
		def git(*arguments):
			subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t.test", *arguments], cwd=self.root, check=True, capture_output=True)
		git("init")
		git("add", "-A")
		git("commit", "-m", "before")
		self.write("mod_l_english.yml", {**MOD["mod_l_english.yml"], "b.9": "An added key in an old file."})
		self.write("new_l_english.yml", {"b.1.t": "The Empty Chair", "b.1.d": "A wholly new line that stands alone."})
		output = self.root / "report.json"
		for arguments in (["--since", "HEAD"], ["--paths", "localisation/new_l_english.yml"]):
			code, printed = self.run_main(*arguments, "--json", str(output))
			report = json.loads(output.read_text(encoding="utf-8"))
			self.assertEqual((code, report["touched_texts"]), (0, 3 if "--since" in arguments else 2), printed)
			self.assertEqual(self.keys(report["titles"]), [["a.1.t", "a.2.t", "b.1.t"]])
			self.assertEqual((report["sentences"], report["openings"]), ([], []))
		self.assertEqual(self.run_main("--since", "no-such-commit")[0], 2)
		self.assertEqual(self.run_main("--language", "french")[0], 2)


if __name__ == "__main__":
	unittest.main()
