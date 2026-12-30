# Private change register

Use equivalent project tooling where present. Otherwise run this standard-library helper from the Git mod root. Keep the register in a trusted, private sibling directory, with a copy per edition. Use mod-relative paths with forward slashes, including for adjacent private drafts. Never run on an untrusted register.

```sh
python .claude/skills/hoi4-mod-wiki/scripts/wiki.py ../wiki.json --init mod-key-1.0
```

Add one entry per stable ID to `pages`. Start with `home`, linking to each major topic. Example of another entry, abbreviated to one illustration:

```json
{
  "crossing": {
    "access": "private",
    "title": "River crossing",
    "aliases": ["Lower valley road"],
    "topics": ["Routes", "Decisions"],
    "article": "../guide/crossing.md",
    "sources": ["common/decisions/crossing.txt", "localisation/english/routes_l_english.yml"],
    "links": ["home"],
    "media": [{
      "original": "../captures/crossing.png",
      "still": "../guide/cost.png",
      "alt": "The crossing button shows a cost of 35 political power",
      "caption": "The decision is unavailable at 30 political power."
    }]
  }
}
```

Use `motion` inside a media record for an array of derivative files. For text alone use `"media": []` with a specific `no_media` reason. Include sources shared by multiple claims on **each** affected page. Add private fields for locators, rights and evidence. Keep one article per Markdown file in this layout. Include all outgoing subject IDs in `links`. The helper accepts a limited offline Markdown format. Use simple relative links as shown below.

```markdown
[Routes](home.md)
![Cost](cost.png)
```

Register every linked article ID and every linked file as an approved still or motion derivative. Each declared article link must appear in the text. Use letters, numbers, underscores, dots, hyphens and slashes in paths, with an optional heading fragment. The helper rejects titles in links, reference links, raw brackets, HTML, external URLs, backslashes, tabs, indented code and code fences. For richer markup use your project's rendered link checker instead.

```sh
python .claude/skills/hoi4-mod-wiki/scripts/wiki.py ../wiki.json --base HEAD
python .claude/skills/hoi4-mod-wiki/scripts/wiki.py ../wiki.json --accept home crossing
python .claude/skills/hoi4-mod-wiki/scripts/wiki.py ../wiki.json --base HEAD
python .claude/skills/hoi4-mod-wiki/scripts/wiki.py ../wiki.json --find "lower valley"
python .claude/skills/hoi4-mod-wiki/scripts/wiki.py ../wiki.json --index
```

- Replace HEAD with the last reviewed revision to include commits since then. Git includes staged, working and nonignored untracked changes. Inspect both sides of renames and removed paths. Start each comparison with an empty `unaffected` object. Add exact path to reason pairs there only for changes with no remaining reader impact. Compare individual source keys within shared files separately, including new events.
- Before acceptance, check subject names, neutral introductions, captions and public aliases in the rendered edition. Keep lesson instructions out of the reference. Correct the article, examples, links and derivatives, then use `--accept` only for IDs actually reviewed. This stores hashes, never decides truth. Remaining stale pages still return failure. Review the register diff for removed records. The helper checks file changes, simple inline local Markdown destinations, declared relationships and reachability. Still test rendered anchors, redirects, visual correctness and disclosure yourself.
- After clearance set `access` to `public` on approved records and recheck. Keep private details on separate records. Only the edition and approved IDs, titles, aliases, topics, links and reverse links enter the UTF-8 search index. Use edition plus ID to resolve a page in the project. Verify every exposed field and the final pages independently. No command uploads or copies articles.
