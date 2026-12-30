"""Inspect a private mod wiki register from the mod root. Never publish files."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
from typing import Any


Record = dict[str, Any]
Pages = dict[str, Record]
Backlinks = dict[str, list[str]]


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def encode(value: object) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n"


def changed(base: str) -> set[str]:
    def names(*args: str) -> set[str]:
        return set(subprocess.check_output(["git", *args], encoding="utf-8").split("\0")) - {""}
    return names("diff", "--no-renames", "--name-only", "-z", "--end-of-options", base, "--") | names(
        "ls-files", "--others", "--exclude-standard", "-z")


def unique_object(pairs: list[tuple[str, Any]]) -> Record:
    result: Record = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key {key!r}")
        result[key] = value
    return result


# A small, closed Markdown subset. Never infer navigation from unparsed markup.
INLINE = re.compile(r"(!?)\[([^\[\]<>\\\n]+)\]\(([\w./-]+(?:#[\w.-]+)?|#[\w.-]+)\)")
UNSUPPORTED = re.compile(r"[\[\]<>\\`]|^ {4}|\t|^[ ]*~~~|\w+://", re.MULTILINE)


def check_article(key: str, page: Record, articles: dict[Path, str], errors: list[str]) -> None:
    article = Path(page["article"])
    if article.suffix.lower() != ".md":
        errors.append(key + ": expected a Markdown article")
        return
    if not article.is_file():
        return
    illustrations = {Path(path).resolve() for media in page["media"]
                     for path in [media["still"], *media.get("motion", [])]}
    text = article.read_text(encoding="utf-8")
    if UNSUPPORTED.search(INLINE.sub("", text)) or re.search(r"[<>\\`]|\w+://", text):
        errors.append(key + ": unsupported markup or link")
        return
    actual = set()
    for image, _, href in INLINE.findall(text):
        path = href.partition("#")[0]
        if not path and not image:
            continue
        if not path or path.startswith("/"):
            errors.append(f"{key}: unsupported destination {href}")
            continue
        target = (article.parent / path).resolve()
        if not target.is_file():
            errors.append(f"{key}: missing local link {href}")
        elif not image and target in articles:
            actual.add(articles[target])
        elif target not in illustrations or target in articles:
            errors.append(f"{key}: unregistered destination {href}")
    for missing in sorted(set(page["links"]) - actual):
        errors.append(f"{key}: missing article link to {missing}")
    for extra in sorted(actual - set(page["links"])):
        errors.append(f"{key}: unregistered article link to {extra}")


def check_page(key: str, page: Record, pages: Pages, incoming: Backlinks, errors: list[str]) -> None:
    if not re.fullmatch(r"[a-z0-9][a-z0-9.-]*", key):
        errors.append("invalid ID " + key)
    if not page.get("sources") or not page.get("title") or not page.get("topics"):
        errors.append(key + ": missing sources, title or topics")
    if page.get("access") not in ("private", "public"):
        errors.append(key + ": specify access")
    for target in page["links"]:
        if target not in pages:
            errors.append(f"{key}: broken link to {target}")
        else:
            incoming[target].append(key)
            if page["access"] == "public" and pages[target]["access"] != "public":
                errors.append(f"{key}: link to withheld subject {target}")


def snapshot_for(key: str, page: Record, edition: str, hashes: dict[str, str], errors: list[str]) -> dict[str, str]:
    def read(path: str) -> str:
        if path not in hashes:
            file = Path(path)
            if not file.is_file():
                errors.append("missing file " + path)
                return "missing"
            hasher = hashlib.sha256()
            with file.open("rb") as stream:
                for block in iter(lambda: stream.read(1024 * 1024), b""):
                    hasher.update(block)
            hashes[path] = hasher.hexdigest()
        return hashes[path]

    files = [page["article"], *page["sources"]]
    for media in page["media"]:
        files.extend([media["original"], media["still"], *media.get("motion", [])])
        if not media.get("alt") or not media.get("caption"):
            errors.append(key + ": missing alt or caption")
    if not page["media"] and not page.get("no_media"):
        errors.append(key + ": missing illustration or reason")
    facts = {k: v for k, v in page.items() if k != "reviewed"}
    snapshot = {p: read(p) for p in files}
    snapshot["#record"] = digest(encode([edition, facts]).encode())
    return snapshot


def public_index(pages: Pages, incoming: Backlinks, errors: list[str]) -> Pages:
    index: Pages = {}
    for key, page in pages.items():
        if page["access"] == "public":
            if not isinstance(page["title"], str) or any(
                not isinstance(page[field], list) or not all(isinstance(item, str) for item in page[field])
                for field in ("topics", "aliases", "links")
            ):
                errors.append(key + ": invalid public metadata")
            index[key] = {field: page[field] for field in ("title", "topics", "aliases", "links")}
    for key, row in index.items():
        row["from"] = sorted(source for source in incoming[key] if source in index)
    seen = set()
    stack = ["home"] if "home" in index else []
    while stack:
        key = stack.pop()
        if key not in seen:
            seen.add(key)
            stack.extend(k for k in index[key]["links"] if k in index)
    for key in sorted(index.keys() - seen):
        errors.append("unreachable public page " + key)
    return index


def inspect(book: Record, paths: set[str], accept: set[str]) -> tuple[list[str], list[str], Pages]:
    pages = book["pages"]
    errors = []
    pending = []
    hashes: dict[str, str] = {}
    incoming: Backlinks = {key: [] for key in pages}
    if "home" not in pages:
        errors.append("missing home")
    if not book["edition"].strip():
        errors.append("missing edition")
    articles = {Path(p["article"]).resolve(): key for key, p in pages.items()}
    if len(articles) != len(pages):
        errors.append("duplicate article path")
    for key, page in pages.items():
        check_page(key, page, pages, incoming, errors)
        check_article(key, page, articles, errors)
        snapshot = snapshot_for(key, page, book["edition"], hashes, errors)
        before = page.get("reviewed", {})
        delta = sorted(p for p in set(before) | set(snapshot) if before.get(p) != snapshot.get(p))
        if delta:
            if key in accept:
                page["reviewed"] = snapshot
            else:
                pending.append(f"{key}: review article and media ({', '.join(delta)})")
    index = public_index(pages, incoming, errors)
    for path in sorted(paths - hashes.keys()):
        if not book.get("unaffected", {}).get(path, "").strip():
            errors.append("unmapped change " + path)
    for key in sorted(accept - pages.keys()):
        errors.append("unknown ID " + key)
    return errors, pending, index


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("register", type=Path)
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--init", metavar="EDITION")
    action.add_argument("--accept", nargs="+", metavar="ID")
    action.add_argument("--index", action="store_true")
    action.add_argument("--find", metavar="WORDS")
    parser.add_argument("--base", help="Git revision to check for unmapped changes")
    args = parser.parse_args()
    file = args.register
    if args.init:
        with file.open("x", encoding="utf-8") as out:
            out.write(encode(dict(edition=args.init, pages={}, unaffected={})))
        return 0
    book = json.loads(file.read_text(encoding="utf-8"), object_pairs_hook=unique_object)
    errors, pending, index = inspect(book, changed(args.base) if args.base else set(), set(args.accept or []))
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    if args.accept:
        temp = file.with_name(file.name + ".tmp")
        with temp.open("x", encoding="utf-8") as out:
            out.write(encode(book))
        temp.replace(file)
    if pending:
        print("\n".join(pending), file=sys.stderr)
        return 1
    if args.find or args.index:
        if args.find:
            words = args.find.casefold().split()
            index = {k: v for k, v in index.items()
                     if all(w in " ".join([k, v["title"], *v["topics"], *v["aliases"]]).casefold() for w in words)}
        print(encode(dict(edition=book["edition"], pages=index)), end="")
    else:
        print(f"{len(book['pages'])} checked, {len(index)} public")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, KeyError, TypeError, ValueError, AttributeError, subprocess.CalledProcessError) as error:
        sys.exit(f"wiki check failed: {error}")
