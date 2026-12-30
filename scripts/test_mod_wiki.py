"""Exercise the installed wiki skill against a disposable decision and guide."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = "hoi4-mod-wiki"


class ModWiki(unittest.TestCase):
    def test_change_and_repair(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            mod = root / "mod"
            source = mod / ".claude/skills" / SKILL
            mirror = mod / ".agents/skills" / SKILL
            shutil.copytree(ROOT / ".claude/skills" / SKILL, source)
            sync = [sys.executable, ROOT / ".tools/sync/sync_skills.py", "--root", mod, "--target", "agents"]
            subprocess.run(sync, check=True, capture_output=True)
            self.assertIn("name: hoi4-mod-wiki", (mirror / "SKILL.md").read_text(encoding="utf-8"))
            for name in ("CLAUDE", "AGENTS"):
                self.assertIn(SKILL, (ROOT / f"{name}_template.md").read_text(encoding="utf-8"))

            def run(*args, fail=False):
                result = subprocess.run([sys.executable, mirror / "scripts/wiki.py", "../wiki.json", *args],
                                        cwd=mod, capture_output=True, encoding="utf-8")
                self.assertEqual(result.returncode, int(fail), result.stderr)
                return result.stderr if fail else result.stdout

            register = root / "wiki.json"
            run("--init", "roads-1")
            rule = mod / "common/decisions/roads.txt"
            rule.parent.mkdir(parents=True)
            rule.write_text("roads = { open_pass = { cost = 20 } }")
            (root / "home.md").write_text("Reach the coast via [the pass](pass.md).")
            (root / "pass.md").write_text("[Routes](home.md)\nSpend 20. ![Cost](cost.svg)")
            diagram = '<svg xmlns="http://www.w3.org/2000/svg"><text x="5" y="20">Pay 20</text></svg>'
            for path in ("original.svg", "cost.svg"):
                (root / path).write_text(diagram)
            photo = dict(original="../original.svg", still="../cost.svg", alt="Pay 20", caption="20 opens the pass")
            book = json.loads(register.read_text())
            common = dict(access="public", topics=["Routes"], aliases=[], sources=["common/decisions/roads.txt"])
            book["pages"] = {
                "home": dict(common, title="Routes", article="../home.md", links=["pass"], media=[], no_media="Index"),
                "pass": dict(common, title="Pass", aliases=["Reach the coast"], article="../pass.md",
                             links=["home"], media=[photo]),
                "hidden": dict(common, access="private", title="Secret", article="../hidden.md", links=["pass"],
                               media=[], no_media="Private notes"),
            }
            (root / "hidden.md").write_text("Secret [pass](pass.md)")
            ids = ["home", "pass", "hidden"]
            register.write_text(json.dumps(book))
            run("--accept", *ids)
            self.assertNotIn("hidden", run("--index"))
            self.assertEqual(json.loads(run("--find", "coast"))["pages"]["pass"]["from"], ["home"])
            # Update the mirror without changing any authored work.
            saved = register.read_bytes()
            home = root / "home.md"
            original = home.read_text()
            for filename in ("secret.png", "notes.txt"):
                (root / filename).write_text("withheld")
            for link in ('[Related](hidden.md "Read more")', '[photo](secret.png)', '[Download](notes.txt)',
                         '[Related][id]\n\n[id]: hidden.md', '<a href="hidden.md">Related</a>', '[Related](hidden.md)'):
                with self.subTest(link=link):
                    home.write_text(original + " " + link)
                    run("--accept", *ids, fail=True)
                    run("--index", fail=True)
                    self.assertEqual(register.read_bytes(), saved)
            home.write_text("No path onward")
            self.assertIn("missing article link", run("--accept", *ids, fail=True))
            self.assertIn("missing article link", run("--index", fail=True))
            home.write_text(original)
            for field in (b'"home":', b'"title":'):
                bad = saved.replace(field, field + b' "lost", ' + field, 1)
                register.write_bytes(bad)
                self.assertIn("duplicate JSON key", run("--accept", *ids, fail=True))
                self.assertEqual(register.read_bytes(), bad)
            register.write_bytes(saved)
            (mirror / "scripts/wiki.py").write_text("# previous version")
            subprocess.run(sync, check=True, capture_output=True)
            subprocess.run([*sync, "--check"], check=True, capture_output=True)
            self.assertEqual(saved, register.read_bytes())
            subprocess.run(["git", "init", "-q"], cwd=mod, check=True)
            tree = subprocess.check_output(["git", "write-tree"], cwd=mod, text=True).strip()
            (mod / ".git/info/exclude").write_text(".claude/\n.agents/\n")
            (mod / "added.txt").write_text("new event")
            self.assertIn("unmapped change added.txt", run("--base", tree, fail=True))
            (mod / "added.txt").unlink()
            run("--base", tree)
            rule.write_text("roads = { open_pass = { cost = 35 } }")
            (root / "original.svg").write_text(diagram.replace("20</", "35</"))
            problem = run("--index", fail=True)
            for reason in ("pass: review", "home: review", "roads.txt", "original.svg"):
                self.assertIn(reason, problem)
            (root / "pass.md").write_text("[Routes](home.md)\nSpend 35. ![Cost](missing.svg)")
            self.assertIn("missing local link", run("--accept", *ids, fail=True))
            self.assertEqual(saved, register.read_bytes())
            (root / "pass.md").write_text("[Routes](home.md)\nSpend 35. ![Cost](cost.svg)")
            (root / "cost.svg").write_text(diagram.replace("20</", "35</"))
            book = json.loads(register.read_text())
            photo.update(alt="Pay 35", caption="30 is now too little")
            book["pages"]["pass"]["media"] = [photo]
            register.write_text(json.dumps(book))
            self.assertIn("cost.svg", run(fail=True))
            run("--accept", *ids)
            self.assertIn("3 checked, 2 public", run())
            book["pages"]["pass"]["links"].append("hidden")
            register.write_text(json.dumps(book))
            self.assertIn("withheld", run("--index", fail=True))


if __name__ == "__main__":
    unittest.main()
